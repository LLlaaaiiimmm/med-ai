import 'package:flutter_test/flutter_test.dart';
import 'package:risk_monitor/data/models/user.dart';

void main() {
  group('User Model Tests', () {
    test('User.fromJson should create a User object', () {
      final json = {
        'id': '1',
        'email': 'test@example.com',
        'first_name': 'John',
        'last_name': 'Doe',
        'phone': '+1234567890',
        'created_at': '2024-01-01T00:00:00.000Z',
        'subscription_expiry': '2024-12-31T00:00:00.000Z',
        'is_active': true,
      };

      final user = User.fromJson(json);

      expect(user.id, '1');
      expect(user.email, 'test@example.com');
      expect(user.firstName, 'John');
      expect(user.lastName, 'Doe');
      expect(user.phone, '+1234567890');
      expect(user.isActive, true);
    });

    test('User.toJson should return a valid JSON map', () {
      final user = User(
        id: '1',
        email: 'test@example.com',
        firstName: 'John',
        lastName: 'Doe',
        createdAt: DateTime(2024, 1, 1),
        isActive: true,
      );

      final json = user.toJson();

      expect(json['id'], '1');
      expect(json['email'], 'test@example.com');
      expect(json['first_name'], 'John');
      expect(json['last_name'], 'Doe');
    });

    test('User.fullName should return full name', () {
      final user = User(
        id: '1',
        email: 'test@example.com',
        firstName: 'John',
        lastName: 'Doe',
        createdAt: DateTime(2024, 1, 1),
        isActive: true,
      );

      expect(user.fullName, 'John Doe');
    });

    test('User.fullName should return email if names are null', () {
      final user = User(
        id: '1',
        email: 'test@example.com',
        createdAt: DateTime(2024, 1, 1),
        isActive: true,
      );

      expect(user.fullName, 'test@example.com');
    });

    test('User.isSubscriptionActive should return true for active subscription', () {
      final user = User(
        id: '1',
        email: 'test@example.com',
        createdAt: DateTime(2024, 1, 1),
        subscriptionExpiry: DateTime.now().add(const Duration(days: 30)),
        isActive: true,
      );

      expect(user.isSubscriptionActive, true);
    });

    test('User.isSubscriptionActive should return false for expired subscription', () {
      final user = User(
        id: '1',
        email: 'test@example.com',
        createdAt: DateTime(2024, 1, 1),
        subscriptionExpiry: DateTime.now().subtract(const Duration(days: 30)),
        isActive: true,
      );

      expect(user.isSubscriptionActive, false);
    });
  });
}
