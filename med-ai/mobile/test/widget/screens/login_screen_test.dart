import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:get/get.dart';
import 'package:risk_monitor/presentation/screens/auth/login_screen.dart';
import 'package:risk_monitor/presentation/controllers/auth_controller.dart';

void main() {
  setUp(() {
    Get.testMode = true;
    Get.put(AuthController());
  });

  tearDown(() {
    Get.reset();
  });

  testWidgets('LoginScreen displays email and password fields', (tester) async {
    await tester.pumpWidget(
      GetMaterialApp(
        home: const LoginScreen(),
      ),
    );

    expect(find.text('Risk Monitor'), findsOneWidget);
    expect(find.byType(TextField), findsNWidgets(2));
    expect(find.text('Sign In'), findsOneWidget);
    expect(find.text('Forgot Password?'), findsOneWidget);
    expect(find.text("Don't have an account?"), findsOneWidget);
  });

  testWidgets('LoginScreen shows error when fields are empty', (tester) async {
    await tester.pumpWidget(
      GetMaterialApp(
        home: const LoginScreen(),
      ),
    );

    await tester.tap(find.text('Sign In'));
    await tester.pumpAndSettle();

    expect(find.text('Please enter your email'), findsOneWidget);
  });

  testWidgets('LoginScreen shows error for invalid email', (tester) async {
    await tester.pumpWidget(
      GetMaterialApp(
        home: const LoginScreen(),
      ),
    );

    await tester.enterText(find.widgetWithText(TextFormField, 'Enter your email'), 'invalid-email');
    await tester.enterText(find.widgetWithText(TextFormField, 'Enter your password'), 'password123');
    await tester.tap(find.text('Sign In'));
    await tester.pumpAndSettle();

    expect(find.text('Please enter a valid email'), findsOneWidget);
  });

  testWidgets('LoginScreen shows error for short password', (tester) async {
    await tester.pumpWidget(
      GetMaterialApp(
        home: const LoginScreen(),
      ),
    );

    await tester.enterText(find.widgetWithText(TextFormField, 'Enter your email'), 'test@example.com');
    await tester.enterText(find.widgetWithText(TextFormField, 'Enter your password'), '123');
    await tester.tap(find.text('Sign In'));
    await tester.pumpAndSettle();

    expect(find.text('Password must be at least 6 characters'), findsOneWidget);
  });
}
