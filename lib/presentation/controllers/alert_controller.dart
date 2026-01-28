import 'package:get/get.dart';
import '../../data/models/alert.dart';
import '../../data/repositories/alert_repository.dart';

class AlertController extends GetxController {
  final AlertRepository _repository = AlertRepository();

  final RxList<Alert> alerts = <Alert>[].obs;
  final RxList<RecommendedAction> actions = <RecommendedAction>[].obs;
  final Rx<Alert?> currentAlert = Rx<Alert?>(null);
  final RxBool isLoading = false.obs;
  final RxBool isLoadingActions = false.obs;
  final RxString errorMessage = ''.obs;

  final RxString filterStatus = 'all'.obs;
  final RxString filterType = ''.obs;
  final RxString sortBy = 'date'.obs;

  @override
  void onInit() {
    super.onInit();
    ever(filterStatus, (_) => applyFilters());
    ever(filterType, (_) => applyFilters());
    ever(sortBy, (_) => applyFilters());
  }

  List<Alert> get filteredAlerts {
    var result = alerts.where((alert) {
      if (filterStatus.value != 'all' && alert.status != filterStatus.value) {
        return false;
      }
      if (filterType.value.isNotEmpty && alert.type != filterType.value) {
        return false;
      }
      return true;
    }).toList();

    if (sortBy.value == 'priority') {
      result.sort((a, b) {
        final priorityOrder = {'high': 0, 'medium': 1, 'low': 2};
        return priorityOrder[a.priority]!.compareTo(priorityOrder[b.priority]!);
      });
    } else {
      result.sort((a, b) => b.createdAt.compareTo(a.createdAt));
    }

    return result;
  }

  int get activeAlertsCount => alerts.where((a) => a.isActive).length;
  int get completedActionsCount => actions.where((a) => a.isCompleted).length;

  Future<void> loadAlerts(String establishmentId, {bool refresh = false}) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final data = await _repository.getAlerts(
        establishmentId,
        status: filterStatus.value == 'all' ? null : filterStatus.value,
        type: filterType.value.isEmpty ? null : filterType.value,
      );

      if (refresh) {
        alerts.assignAll(data);
      } else {
        alerts.assignAll(data);
      }
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> loadAlert(String id) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final alert = await _repository.getAlert(id);
      currentAlert.value = alert;

      final index = alerts.indexWhere((a) => a.id == id);
      if (index != -1) {
        alerts[index] = alert;
      }
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> loadActions(String alertId) async {
    try {
      isLoadingActions.value = true;
      errorMessage.value = '';

      final data = await _repository.getActions(alertId);
      actions.assignAll(data);

      if (currentAlert.value != null && currentAlert.value!.id == alertId) {
        currentAlert.update((val) {
          val?.actions = data;
        });
      }
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoadingActions.value = false;
    }
  }

  Future<void> markAlertAsRead(String id) async {
    try {
      final alert = await _repository.markAlertAsRead(id);
      currentAlert.value = alert;

      final index = alerts.indexWhere((a) => a.id == id);
      if (index != -1) {
        alerts[index] = alert;
      }
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    }
  }

  Future<void> updateAlertStatus(String id, String status) async {
    try {
      final alert = await _repository.updateAlertStatus(id, status);
      currentAlert.value = alert;

      final index = alerts.indexWhere((a) => a.id == id);
      if (index != -1) {
        alerts[index] = alert;
      }

      Get.snackbar('Success', 'Alert status updated');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
      rethrow;
    }
  }

  Future<void> updateActionStatus(String id, String status) async {
    try {
      final action = await _repository.updateActionStatus(id, status);

      final index = actions.indexWhere((a) => a.id == id);
      if (index != -1) {
        actions[index] = action;
      }

      if (currentAlert.value != null) {
        final alertIndex = alerts.indexWhere((a) => a.id == currentAlert.value!.id);
        if (alertIndex != -1) {
          final actionIndex = alerts[alertIndex].actions?.indexWhere((a) => a.id == id) ?? -1;
          if (actionIndex != -1) {
            alerts[alertIndex].actions?[actionIndex] = action;
          }
        }
      }

      Get.snackbar('Success', 'Action status updated');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    }
  }

  Future<void> addComment(String alertId, String content) async {
    try {
      final comment = await _repository.addComment(alertId, content);

      if (currentAlert.value != null && currentAlert.value!.id == alertId) {
        currentAlert.update((val) {
          val?.comments ??= [];
          val?.comments?.add(comment);
        });
      }

      Get.snackbar('Success', 'Comment added');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    }
  }

  void applyFilters() {
    update();
  }

  void clearFilters() {
    filterStatus.value = 'all';
    filterType.value = '';
    sortBy.value = 'date';
  }
}
