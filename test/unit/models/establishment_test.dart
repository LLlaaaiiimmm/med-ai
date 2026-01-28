import 'package:flutter_test/flutter_test.dart';
import 'package:risk_monitor/data/models/establishment.dart';

void main() {
  group('Establishment Model Tests', () {
    test('Establishment.fromJson should create an Establishment object', () {
      final json = {
        'id': '1',
        'name': 'Test Lounge',
        'address': '123 Test St',
        'phone': '+1234567890',
        'description': 'Test description',
        'licenses': ['License #1', 'License #2'],
        'created_at': '2024-01-01T00:00:00.000Z',
        'updated_at': '2024-01-01T00:00:00.000Z',
        'active_alerts_count': 5,
        'pending_actions_count': 3,
      };

      final establishment = Establishment.fromJson(json);

      expect(establishment.id, '1');
      expect(establishment.name, 'Test Lounge');
      expect(establishment.address, '123 Test St');
      expect(establishment.phone, '+1234567890');
      expect(establishment.description, 'Test description');
      expect(establishment.licenses, ['License #1', 'License #2']);
      expect(establishment.activeAlertsCount, 5);
      expect(establishment.pendingActionsCount, 3);
    });

    test('Establishment.copyWith should create a copy with updated values', () {
      final establishment = Establishment(
        id: '1',
        name: 'Original Name',
        address: '123 Original St',
        createdAt: DateTime(2024, 1, 1),
        updatedAt: DateTime(2024, 1, 1),
      );

      final updated = establishment.copyWith(
        name: 'Updated Name',
        activeAlertsCount: 10,
      );

      expect(updated.id, '1');
      expect(updated.name, 'Updated Name');
      expect(updated.address, '123 Original St');
      expect(updated.activeAlertsCount, 10);
    });

    test('Establishment.toJson should return a valid JSON map', () {
      final establishment = Establishment(
        id: '1',
        name: 'Test Lounge',
        address: '123 Test St',
        createdAt: DateTime(2024, 1, 1),
        updatedAt: DateTime(2024, 1, 1),
        licenses: ['License #1'],
      );

      final json = establishment.toJson();

      expect(json['id'], '1');
      expect(json['name'], 'Test Lounge');
      expect(json['address'], '123 Test St');
      expect(json['licenses'], ['License #1']);
    });
  });
}
