class Establishment {
  final String id;
  final String name;
  final String address;
  final String? phone;
  final String? description;
  final List<String>? licenses;
  final DateTime createdAt;
  final DateTime updatedAt;
  final int activeAlertsCount;
  final int pendingActionsCount;

  Establishment({
    required this.id,
    required this.name,
    required this.address,
    this.phone,
    this.description,
    this.licenses,
    required this.createdAt,
    required this.updatedAt,
    this.activeAlertsCount = 0,
    this.pendingActionsCount = 0,
  });

  factory Establishment.fromJson(Map<String, dynamic> json) {
    return Establishment(
      id: json['id'] as String,
      name: json['name'] as String,
      address: json['address'] as String,
      phone: json['phone'] as String?,
      description: json['description'] as String?,
      licenses: (json['licenses'] as List<dynamic>?)
          ?.map((e) => e as String)
          .toList(),
      createdAt: DateTime.parse(json['created_at'] as String),
      updatedAt: DateTime.parse(json['updated_at'] as String),
      activeAlertsCount: json['active_alerts_count'] as int? ?? 0,
      pendingActionsCount: json['pending_actions_count'] as int? ?? 0,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'address': address,
      'phone': phone,
      'description': description,
      'licenses': licenses,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  Establishment copyWith({
    String? id,
    String? name,
    String? address,
    String? phone,
    String? description,
    List<String>? licenses,
    DateTime? createdAt,
    DateTime? updatedAt,
    int? activeAlertsCount,
    int? pendingActionsCount,
  }) {
    return Establishment(
      id: id ?? this.id,
      name: name ?? this.name,
      address: address ?? this.address,
      phone: phone ?? this.phone,
      description: description ?? this.description,
      licenses: licenses ?? this.licenses,
      createdAt: createdAt ?? this.createdAt,
      updatedAt: updatedAt ?? this.updatedAt,
      activeAlertsCount: activeAlertsCount ?? this.activeAlertsCount,
      pendingActionsCount: pendingActionsCount ?? this.pendingActionsCount,
    );
  }
}
