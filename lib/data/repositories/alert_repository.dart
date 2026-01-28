import 'package:dio/dio.dart';
import '../models/alert.dart';
import '../services/api_service.dart';

class AlertRepository {
  final ApiService _api = ApiService();

  Future<List<Alert>> getAlerts(String establishmentId, {String? status, String? type}) async {
    try {
      final queryParams = <String, dynamic>{};
      if (status != null) queryParams['status'] = status;
      if (type != null) queryParams['type'] = type;

      final response = await _api.dio.get(
        '/alerts/$establishmentId',
        queryParameters: queryParams.isNotEmpty ? queryParams : null,
      );

      if (response.statusCode == 200) {
        final List<dynamic> data = response.data;
        return data.map((e) => Alert.fromJson(e)).toList();
      } else {
        throw Exception('Failed to load alerts');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load alerts');
    }
  }

  Future<Alert> getAlert(String id) async {
    try {
      final response = await _api.dio.get('/alerts/details/$id');

      if (response.statusCode == 200) {
        return Alert.fromJson(response.data);
      } else {
        throw Exception('Failed to load alert');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load alert');
    }
  }

  Future<List<RecommendedAction>> getActions(String alertId) async {
    try {
      final response = await _api.dio.get('/actions/$alertId');

      if (response.statusCode == 200) {
        final List<dynamic> data = response.data;
        return data.map((e) => RecommendedAction.fromJson(e)).toList();
      } else {
        throw Exception('Failed to load actions');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load actions');
    }
  }

  Future<Alert> markAlertAsRead(String id) async {
    try {
      final response = await _api.dio.put('/alerts/$id/read');

      if (response.statusCode == 200) {
        return Alert.fromJson(response.data);
      } else {
        throw Exception('Failed to mark alert as read');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to mark alert as read');
    }
  }

  Future<Alert> updateAlertStatus(String id, String status) async {
    try {
      final response = await _api.dio.put('/alerts/$id/status', data: {
        'status': status,
      });

      if (response.statusCode == 200) {
        return Alert.fromJson(response.data);
      } else {
        throw Exception('Failed to update alert status');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to update alert status');
    }
  }

  Future<RecommendedAction> updateActionStatus(String id, String status) async {
    try {
      final response = await _api.dio.put('/actions/$id/status', data: {
        'status': status,
      });

      if (response.statusCode == 200) {
        return RecommendedAction.fromJson(response.data);
      } else {
        throw Exception('Failed to update action status');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to update action status');
    }
  }

  Future<AlertComment> addComment(String alertId, String content) async {
    try {
      final response = await _api.dio.post('/alerts/$alertId/comments', data: {
        'content': content,
      });

      if (response.statusCode == 201) {
        return AlertComment.fromJson(response.data);
      } else {
        throw Exception('Failed to add comment');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to add comment');
    }
  }
}
