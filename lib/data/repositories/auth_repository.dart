import 'package:dio/dio.dart';
import '../models/user.dart';
import '../services/api_service.dart';

class AuthRepository {
  final ApiService _api = ApiService();

  Future<User> login(String email, String password) async {
    try {
      final response = await _api.dio.post('/auth/login', data: {
        'email': email,
        'password': password,
      });

      if (response.statusCode == 200) {
        final data = response.data;
        return User.fromJson(data['user']);
      } else {
        throw Exception('Login failed');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Login failed');
    }
  }

  Future<User> register(String email, String password, String firstName, String lastName) async {
    try {
      final response = await _api.dio.post('/auth/register', data: {
        'email': email,
        'password': password,
        'first_name': firstName,
        'last_name': lastName,
      });

      if (response.statusCode == 201) {
        final data = response.data;
        return User.fromJson(data['user']);
      } else {
        throw Exception('Registration failed');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Registration failed');
    }
  }

  Future<void> forgotPassword(String email) async {
    try {
      final response = await _api.dio.post('/auth/forgot-password', data: {
        'email': email,
      });

      if (response.statusCode != 200) {
        throw Exception('Error');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Error');
    }
  }

  Future<void> resetPassword(String token, String newPassword) async {
    try {
      final response = await _api.dio.post('/auth/reset-password', data: {
        'token': token,
        'password': newPassword,
      });

      if (response.statusCode != 200) {
        throw Exception('Error');
      }
    } on DioException catch (e) {
      throw Exception(e.response?.data['message'] ?? 'Error');
    }
  }

  Future<void> logout() async {
    try {
      await _api.dio.post('/auth/logout');
    } catch (e) {
    }
  }
}
