class AppConstants {
  AppConstants._();

  static const String appName = 'Risk Monitor';
  static const String appVersion = '1.0.0';

  // API
  static const String apiBaseUrl = 'https://api.riskmonitor.com/api/v1';
  static const int connectTimeout = 30000;
  static const int receiveTimeout = 30000;
  static const int sendTimeout = 30000;

  // Storage Keys
  static const String accessTokenKey = 'access_token';
  static const String refreshTokenKey = 'refresh_token';
  static const String userKey = 'user_data';
  static const String languageKey = 'language';
  static const String themeKey = 'theme_mode';
  static const String notificationsKey = 'notifications_enabled';

  // Languages
  static const String defaultLanguage = 'ru';
  static const List<String> supportedLanguages = ['ru', 'en'];

  // Risk Categories
  static const String riskRegulatory = 'regulatory';
  static const String riskFinancial = 'financial';
  static const String riskSupply = 'supply';
  static const String riskReputation = 'reputation';
  static const String riskLicense = 'license';

  // Alert Status
  static const String alertStatusActive = 'active';
  static const String alertStatusCompleted = 'completed';
  static const String alertStatusClosed = 'closed';

  // Action Status
  static const String actionStatusPending = 'pending';
  static const String actionStatusInProgress = 'in_progress';
  static const String actionStatusCompleted = 'completed';

  // Priority
  static const String priorityHigh = 'high';
  static const String priorityMedium = 'medium';
  static const String priorityLow = 'low';

  // Pagination
  static const int defaultPageSize = 20;
}
