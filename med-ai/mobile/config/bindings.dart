import 'package:get/get.dart';
import '../presentation/controllers/auth_controller.dart';
import '../presentation/controllers/settings_controller.dart';
import '../presentation/controllers/establishment_controller.dart';
import '../presentation/controllers/alert_controller.dart';
import '../presentation/controllers/subscription_controller.dart';

class InitialBindings extends Bindings {
  @override
  void dependencies() {
    Get.put(AuthController(), permanent: true);
    Get.put(SettingsController(), permanent: true);
    Get.lazyPut(() => EstablishmentController());
    Get.lazyPut(() => AlertController());
    Get.lazyPut(() => SubscriptionController());
  }
}
