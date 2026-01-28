import 'package:get/get.dart';
import '../presentation/screens/auth/login_screen.dart';
import '../presentation/screens/auth/register_screen.dart';
import '../presentation/screens/auth/forgot_password_screen.dart';
import '../presentation/screens/dashboard/dashboard_screen.dart';
import '../presentation/screens/establishment/establishment_detail_screen.dart';
import '../presentation/screens/establishment/establishment_form_screen.dart';
import '../presentation/screens/alerts/alerts_list_screen.dart';
import '../presentation/screens/alerts/alert_detail_screen.dart';
import '../presentation/screens/profile/profile_screen.dart';
import '../presentation/screens/subscription/subscription_screen.dart';

class AppRoutes {
  static const String login = '/login';
  static const String register = '/register';
  static const String forgotPassword = '/forgot-password';
  static const String dashboard = '/dashboard';
  static const String establishmentDetail = '/establishment/:id';
  static const String establishmentCreate = '/establishment/create';
  static const String establishmentEdit = '/establishment/:id/edit';
  static const String alertsList = '/alerts/:establishmentId';
  static const String alertDetail = '/alert/:id';
  static const String profile = '/profile';
  static const String subscription = '/subscription';
  static const String subscriptionHistory = '/subscription/history';

  static final List<GetPage> routes = [
    GetPage(
      name: login,
      page: () => const LoginScreen(),
    ),
    GetPage(
      name: register,
      page: () => const RegisterScreen(),
    ),
    GetPage(
      name: forgotPassword,
      page: () => const ForgotPasswordScreen(),
    ),
    GetPage(
      name: dashboard,
      page: () => const DashboardScreen(),
    ),
    GetPage(
      name: establishmentDetail,
      page: () => const EstablishmentDetailScreen(),
    ),
    GetPage(
      name: establishmentCreate,
      page: () => const EstablishmentFormScreen(),
    ),
    GetPage(
      name: establishmentEdit,
      page: () => const EstablishmentFormScreen(),
    ),
    GetPage(
      name: alertsList,
      page: () => const AlertsListScreen(),
    ),
    GetPage(
      name: alertDetail,
      page: () => const AlertDetailScreen(),
    ),
    GetPage(
      name: profile,
      page: () => const ProfileScreen(),
    ),
    GetPage(
      name: subscription,
      page: () => const SubscriptionScreen(),
    ),
  ];
}
