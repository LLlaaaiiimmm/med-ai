import 'package:get/get.dart';
import '../../data/services/storage_service.dart';

class SettingsController extends GetxController {
  final StorageService _storage = StorageService();

  final RxString language = 'ru'.obs;
  final RxString themeMode = 'system'.obs;
  final RxBool notificationsEnabled = true.obs;

  @override
  void onInit() {
    super.onInit();
    _loadSettings();
  }

  Future<void> _loadSettings() async {
    language.value = _storage.getLanguage();
    themeMode.value = _storage.getThemeMode();
    notificationsEnabled.value = _storage.getNotificationsEnabled();
  }

  Future<void> setLanguage(String lang) async {
    await _storage.setLanguage(lang);
    language.value = lang;
    Get.updateLocale(Locale(lang));
  }

  Future<void> setThemeMode(String mode) async {
    await _storage.setThemeMode(mode);
    themeMode.value = mode;

    if (mode == 'dark') {
      Get.changeThemeMode(ThemeMode.dark);
    } else if (mode == 'light') {
      Get.changeThemeMode(ThemeMode.light);
    } else {
      Get.changeThemeMode(ThemeMode.system);
    }
  }

  Future<void> toggleNotifications(bool enabled) async {
    await _storage.setNotificationsEnabled(enabled);
    notificationsEnabled.value = enabled;
  }
}
