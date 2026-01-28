import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../../core/constants/app_constants.dart';

class StorageService {
  static final StorageService _instance = StorageService._internal();
  factory StorageService() => _instance;

  final FlutterSecureStorage _secureStorage = const FlutterSecureStorage();
  SharedPreferences? _prefs;

  StorageService._internal();

  Future<void> init() async {
    _prefs = await SharedPreferences.getInstance();
  }

  // Secure Storage (for tokens)
  Future<void> setAccessToken(String token) async {
    await _secureStorage.write(key: AppConstants.accessTokenKey, value: token);
  }

  Future<String?> getAccessToken() async {
    return await _secureStorage.read(key: AppConstants.accessTokenKey);
  }

  Future<void> setRefreshToken(String token) async {
    await _secureStorage.write(key: AppConstants.refreshTokenKey, value: token);
  }

  Future<String?> getRefreshToken() async {
    return await _secureStorage.read(key: AppConstants.refreshTokenKey);
  }

  Future<void> clearTokens() async {
    await _secureStorage.delete(key: AppConstants.accessTokenKey);
    await _secureStorage.delete(key: AppConstants.refreshTokenKey);
  }

  // Shared Preferences (for settings)
  Future<void> setLanguage(String language) async {
    await _prefs?.setString(AppConstants.languageKey, language);
  }

  String getLanguage() {
    return _prefs?.getString(AppConstants.languageKey) ?? AppConstants.defaultLanguage;
  }

  Future<void> setThemeMode(String themeMode) async {
    await _prefs?.setString(AppConstants.themeKey, themeMode);
  }

  String getThemeMode() {
    return _prefs?.getString(AppConstants.themeKey) ?? 'system';
  }

  Future<void> setNotificationsEnabled(bool enabled) async {
    await _prefs?.setBool(AppConstants.notificationsKey, enabled);
  }

  bool getNotificationsEnabled() {
    return _prefs?.getBool(AppConstants.notificationsKey) ?? true;
  }

  // User Data
  Future<void> setUser(Map<String, dynamic> userData) async {
    await _prefs?.setString(AppConstants.userKey, userData.toString());
  }

  Map<String, dynamic>? getUser() {
    final userString = _prefs?.getString(AppConstants.userKey);
    if (userString != null) {
      return {};
    }
    return null;
  }

  Future<void> clearUser() async {
    await _prefs?.remove(AppConstants.userKey);
  }

  Future<void> clearAll() async {
    await clearTokens();
    await clearUser();
    await _prefs?.clear();
  }
}
