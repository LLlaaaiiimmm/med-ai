import 'package:flutter/material.dart';

class AppColors {
  AppColors._();

  // Primary Colors
  static const Color primary = Color(0xFF2563EB);
  static const Color primaryDark = Color(0xFF1E40AF);
  static const Color primaryLight = Color(0xFF60A5FA);

  // Risk Colors
  static const Color danger = Color(0xFFDC2626); // Red for critical alerts
  static const Color warning = Color(0xFFF59E0B); // Yellow for warnings
  static const Color success = Color(0xFF10B981); // Green for completed
  static const Color neutral = Color(0xFF6B7280); // Gray for closed

  // Background Colors
  static const Color background = Color(0xFFFFFFFF);
  static const Color backgroundDark = Color(0xFF111827);
  static const Color surface = Color(0xFFF3F4F6);
  static const Color surfaceDark = Color(0xFF1F2937);

  // Text Colors
  static const Color textPrimary = Color(0xFF111827);
  static const Color textPrimaryDark = Color(0xFFF9FAFB);
  static const Color textSecondary = Color(0xFF6B7280);
  static const Color textSecondaryDark = Color(0xFF9CA3AF);

  // Border Colors
  static const Color border = Color(0xFFE5E7EB);
  static const Color borderDark = Color(0xFF374151);

  // Other Colors
  static const Color shadow = Color(0x1A000000);
  static const Color overlay = Color(0x80000000);
}
