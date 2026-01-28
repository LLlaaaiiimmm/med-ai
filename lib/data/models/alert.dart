class Alert {
  final String id;
  final String establishmentId;
  final String type;
  final String title;
  final String description;
  final String status;
  final String priority;
  final DateTime createdAt;
  final DateTime? dueDate;
  final bool isRead;
  final List<RecommendedAction>? actions;
  final List<AlertComment>? comments;

  Alert({
    required this.id,
    required this.establishmentId,
    required this.type,
    required this.title,
    required this.description,
    required this.status,
    required this.priority,
    required this.createdAt,
    this.dueDate,
    this.isRead = false,
    this.actions,
    this.comments,
  });

  factory Alert.fromJson(Map<String, dynamic> json) {
    return Alert(
      id: json['id'] as String,
      establishmentId: json['establishment_id'] as String,
      type: json['type'] as String,
      title: json['title'] as String,
      description: json['description'] as String,
      status: json['status'] as String,
      priority: json['priority'] as String,
      createdAt: DateTime.parse(json['created_at'] as String),
      dueDate: json['due_date'] != null
          ? DateTime.parse(json['due_date'] as String)
          : null,
      isRead: json['is_read'] as bool? ?? false,
      actions: (json['actions'] as List<dynamic>?)
          ?.map((e) => RecommendedAction.fromJson(e as Map<String, dynamic>))
          .toList(),
      comments: (json['comments'] as List<dynamic>?)
          ?.map((e) => AlertComment.fromJson(e as Map<String, dynamic>))
          .toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'establishment_id': establishmentId,
      'type': type,
      'title': title,
      'description': description,
      'status': status,
      'priority': priority,
      'created_at': createdAt.toIso8601String(),
      'due_date': dueDate?.toIso8601String(),
      'is_read': isRead,
      'actions': actions?.map((e) => e.toJson()).toList(),
      'comments': comments?.map((e) => e.toJson()).toList(),
    };
  }

  bool get isActive => status == 'active';
  bool get isCompleted => status == 'completed';
  bool get isClosed => status == 'closed';
  bool get isOverdue => dueDate != null && DateTime.now().isAfter(dueDate!);
}

class RecommendedAction {
  final String id;
  final String alertId;
  final String title;
  final String description;
  final String status;
  final String priority;
  final DateTime deadline;
  final DateTime? completedAt;

  RecommendedAction({
    required this.id,
    required this.alertId,
    required this.title,
    required this.description,
    required this.status,
    required this.priority,
    required this.deadline,
    this.completedAt,
  });

  factory RecommendedAction.fromJson(Map<String, dynamic> json) {
    return RecommendedAction(
      id: json['id'] as String,
      alertId: json['alert_id'] as String,
      title: json['title'] as String,
      description: json['description'] as String,
      status: json['status'] as String,
      priority: json['priority'] as String,
      deadline: DateTime.parse(json['deadline'] as String),
      completedAt: json['completed_at'] != null
          ? DateTime.parse(json['completed_at'] as String)
          : null,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'alert_id': alertId,
      'title': title,
      'description': description,
      'status': status,
      'priority': priority,
      'deadline': deadline.toIso8601String(),
      'completed_at': completedAt?.toIso8601String(),
    };
  }

  bool get isPending => status == 'pending';
  bool get isInProgress => status == 'in_progress';
  bool get isCompleted => status == 'completed';
  bool get isOverdue => !isCompleted && DateTime.now().isAfter(deadline);
}

class AlertComment {
  final String id;
  final String alertId;
  final String userId;
  final String userName;
  final String content;
  final DateTime createdAt;

  AlertComment({
    required this.id,
    required this.alertId,
    required this.userId,
    required this.userName,
    required this.content,
    required this.createdAt,
  });

  factory AlertComment.fromJson(Map<String, dynamic> json) {
    return AlertComment(
      id: json['id'] as String,
      alertId: json['alert_id'] as String,
      userId: json['user_id'] as String,
      userName: json['user_name'] as String,
      content: json['content'] as String,
      createdAt: DateTime.parse(json['created_at'] as String),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'alert_id': alertId,
      'user_id': userId,
      'user_name': userName,
      'content': content,
      'created_at': createdAt.toIso8601String(),
    };
  }
}
