import 'package:get/get.dart';
import '../../data/models/subscription.dart';
import '../../data/repositories/subscription_repository.dart';

class SubscriptionController extends GetxController {
  final SubscriptionRepository _repository = SubscriptionRepository();

  final Rx<Subscription?> subscription = Rx<Subscription?>(null);
  final RxList<Payment> paymentHistory = <Payment>[].obs;
  final RxBool isLoading = false.obs;
  final RxBool isProcessingPayment = false.obs;
  final RxString errorMessage = ''.obs;

  bool get isSubscriptionActive => subscription.value?.isActive ?? false;
  bool get isSubscriptionExpired => subscription.value?.isExpired ?? false;

  @override
  void onInit() {
    super.onInit();
    loadSubscription();
  }

  Future<void> loadSubscription() async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final userId = Get.find<AuthController>().currentUser.value?.id;
      if (userId == null) return;

      final sub = await _repository.getSubscription(userId);
      subscription.value = sub;
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> loadPaymentHistory(String userId) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final history = await _repository.getPaymentHistory(userId);
      paymentHistory.assignAll(history);
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> createSubscription(String plan, String paymentMethod) async {
    try {
      isProcessingPayment.value = true;
      errorMessage.value = '';

      final sub = await _repository.createSubscription(plan, paymentMethod);
      subscription.value = sub;

      Get.snackbar('Success', 'Subscription created successfully');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
      rethrow;
    } finally {
      isProcessingPayment.value = false;
    }
  }

  Future<void> renewSubscription(String paymentMethod) async {
    try {
      isProcessingPayment.value = true;
      errorMessage.value = '';

      if (subscription.value == null) {
        throw Exception('No subscription to renew');
      }

      final sub = await _repository.renewSubscription(
        subscription.value!.id,
        paymentMethod,
      );
      subscription.value = sub;

      Get.snackbar('Success', 'Subscription renewed successfully');
      await loadPaymentHistory(subscription.value!.userId);
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
      rethrow;
    } finally {
      isProcessingPayment.value = false;
    }
  }

  String getSubscriptionPlanName(String plan) {
    switch (plan) {
      case 'monthly':
        return 'Monthly';
      case 'yearly':
        return 'Yearly';
      default:
        return plan;
    }
  }
}
