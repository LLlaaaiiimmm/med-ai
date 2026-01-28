import 'package:dio/dio.dart';
import '../models/establishment.dart';
import '../services/api_service.dart';

class EstablishmentRepository {
  final ApiService _api = ApiService();

  Future<List<Establishment>> getEstablishments() async {
    try {
      final response = await _api.dio.get('/establishments');

      if (response.statusCode == 200) {
        final List<dynamic> data = response.data;
        return data.map((e) => Establishment.fromJson(e)).toList();
      } else {
        throw Exception('Failed to load establishments');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load establishments');
    }
  }

  Future<Establishment> getEstablishment(String id) async {
    try {
      final response = await _api.dio.get('/establishments/$id');

      if (response.statusCode == 200) {
        return Establishment.fromJson(response.data);
      } else {
        throw Exception('Failed to load establishment');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to load establishment');
    }
  }

  Future<Establishment> createEstablishment(Map<String, dynamic> data) async {
    try {
      final response = await _api.dio.post('/establishments', data: data);

      if (response.statusCode == 201) {
        return Establishment.fromJson(response.data);
      } else {
        throw Exception('Failed to create establishment');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to create establishment');
    }
  }

  Future<Establishment> updateEstablishment(String id, Map<String, dynamic> data) async {
    try {
      final response = await _api.dio.put('/establishments/$id', data: data);

      if (response.statusCode == 200) {
        return Establishment.fromJson(response.data);
      } else {
        throw Exception('Failed to update establishment');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to update establishment');
    }
  }

  Future<void> deleteEstablishment(String id) async {
    try {
      final response = await _api.dio.delete('/establishments/$id');

      if (response.statusCode != 200) {
        throw Exception('Failed to delete establishment');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Failed to delete establishment');
    }
  }
}
