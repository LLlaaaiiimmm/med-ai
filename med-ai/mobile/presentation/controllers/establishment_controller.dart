import 'package:get/get.dart';
import '../../data/models/establishment.dart';
import '../../data/repositories/establishment_repository.dart';

class EstablishmentController extends GetxController {
  final EstablishmentRepository _repository = EstablishmentRepository();

  final RxList<Establishment> establishments = <Establishment>[].obs;
  final Rx<Establishment?> currentEstablishment = Rx<Establishment?>(null);
  final RxBool isLoading = false.obs;
  final RxBool isLoadingDetail = false.obs;
  final RxString errorMessage = ''.obs;

  int get totalActiveAlerts => establishments.fold(0, (sum, e) => sum + e.activeAlertsCount);
  int get totalPendingActions => establishments.fold(0, (sum, e) => sum + e.pendingActionsCount);

  @override
  void onInit() {
    super.onInit();
    loadEstablishments();
  }

  Future<void> loadEstablishments() async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final data = await _repository.getEstablishments();
      establishments.assignAll(data);
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> loadEstablishment(String id) async {
    try {
      isLoadingDetail.value = true;
      errorMessage.value = '';

      final establishment = await _repository.getEstablishment(id);
      currentEstablishment.value = establishment;

      final index = establishments.indexWhere((e) => e.id == id);
      if (index != -1) {
        establishments[index] = establishment;
      }
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoadingDetail.value = false;
    }
  }

  Future<void> createEstablishment(Map<String, dynamic> data) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final establishment = await _repository.createEstablishment(data);
      establishments.add(establishment);
      currentEstablishment.value = establishment;

      Get.snackbar('Success', 'Establishment created successfully');
      Get.back();
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
      rethrow;
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> updateEstablishment(String id, Map<String, dynamic> data) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final establishment = await _repository.updateEstablishment(id, data);
      currentEstablishment.value = establishment;

      final index = establishments.indexWhere((e) => e.id == id);
      if (index != -1) {
        establishments[index] = establishment;
      }

      Get.snackbar('Success', 'Establishment updated successfully');
      Get.back();
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
      rethrow;
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> deleteEstablishment(String id) async {
    try {
      isLoading.value = true;

      await _repository.deleteEstablishment(id);
      establishments.removeWhere((e) => e.id == id);

      if (currentEstablishment.value?.id == id) {
        currentEstablishment.value = null;
      }

      Get.snackbar('Success', 'Establishment deleted successfully');
      Get.back();
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    } finally {
      isLoading.value = false;
    }
  }

  void setCurrentEstablishment(Establishment establishment) {
    currentEstablishment.value = establishment;
  }
}
