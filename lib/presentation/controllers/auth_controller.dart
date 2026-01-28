import 'package:get/get.dart';
import '../../data/models/user.dart';
import '../../data/repositories/auth_repository.dart';
import '../../data/services/storage_service.dart';

class AuthController extends GetxController {
  final AuthRepository _authRepository = AuthRepository();
  final StorageService _storage = StorageService();

  final Rx<User?> currentUser = Rx<User?>(null);
  final RxBool isLoggedIn = false.obs;
  final RxBool isLoading = false.obs;
  final RxString errorMessage = ''.obs;

  @override
  void onInit() {
    super.onInit();
    _checkAuthStatus();
  }

  Future<void> _checkAuthStatus() async {
    final token = await _storage.getAccessToken();
    if (token != null) {
      isLoggedIn.value = true;
    }
  }

  Future<void> login(String email, String password) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final user = await _authRepository.login(email, password);
      currentUser.value = user;
      isLoggedIn.value = true;

      Get.snackbar('Success', 'Welcome back, ${user.fullName}!');
      Get.offAllNamed('/dashboard');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> register(String email, String password, String firstName, String lastName) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      final user = await _authRepository.register(email, password, firstName, lastName);
      currentUser.value = user;
      isLoggedIn.value = true;

      Get.snackbar('Success', 'Account created successfully!');
      Get.offAllNamed('/dashboard');
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> forgotPassword(String email) async {
    try {
      isLoading.value = true;
      errorMessage.value = '';

      await _authRepository.forgotPassword(email);
      Get.snackbar('Success', 'Password reset link sent to your email');
      Get.back();
    } catch (e) {
      errorMessage.value = e.toString().replaceAll('Exception: ', '');
      Get.snackbar('Error', errorMessage.value);
    } finally {
      isLoading.value = false;
    }
  }

  Future<void> logout() async {
    try {
      await _authRepository.logout();
    } catch (e) {
    } finally {
      currentUser.value = null;
      isLoggedIn.value = false;
      await _storage.clearAll();
      Get.offAllNamed('/login');
    }
  }

  bool get isSubscriptionActive => currentUser.value?.isSubscriptionActive ?? false;
}
