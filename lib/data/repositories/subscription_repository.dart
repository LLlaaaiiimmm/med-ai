import 'package:dio/dio.dart';
import '../models/subscription.dart';
import '../services/api_service.dart';

class SubscriptionRepository {
  final ApiService _api = ApiService();

  Future<Subscription> getSubscription(String userId) async {
    try {
      final response = await _api.dio.get('/subscriptions/$userId');

      if (response.statusCode == 200) {
        return Subscription.fromJson(response.data);
      } else {
        throw Exception('Failed to load subscription');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load subscription');
    }
  }

  Future<Subscription> createSubscription(String plan, String paymentMethod) async {
    try {
      final response = await _api.dio.post('/subscriptions', data: {
        'plan': plan,
        'payment_method': paymentMethod,
      });

      if (response.statusCode == 201) {
        return Subscription.fromJson(response.data);
      } else {
        throw Exception('Failed to create subscription');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to create subscription');
    }
  }

  Future<Subscription> renewSubscription(String subscriptionId, String paymentMethod) async {
    try {
      final response = await _api.dio.post('/subscriptions/$subscriptionId/renew', data: {
        'payment_method': paymentMethod,
      });

      if (response.statusCode == 200) {
        return Subscription.fromJson(response.data);
      } else {
        throw Exception('Failed to renew subscription');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to renew subscription');
    }
  }

  Future<List<Payment>> getPaymentHistory(String userId) async {
    try {
      final response = await _api.dio.get('/subscriptions/$userId/payments');

      if (response.statusCode == 200) {
        final List<dynamic> data = response.data;
        return data.map((e) => Payment.fromJson(e)).toList();
      } else {
        throw Exception('Failed to load payment history');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load payment history');
    }
  }
}
