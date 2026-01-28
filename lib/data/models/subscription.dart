class Subscription {
  final String id;
  final String userId;
  final String plan;
  final String status;
  final DateTime startDate;
  final DateTime endDate;
  final double price;
  final String currency;
  final List<Payment>? paymentHistory;

  Subscription({
    required this.id,
    required this.userId,
    required this.plan,
    required this.status,
    required this.startDate,
    required this.endDate,
    required this.price,
    required this.currency,
    this.paymentHistory,
  });

  factory Subscription.fromJson(Map<String, dynamic> json) {
    return Subscription(
      id: json['id'] as String,
      userId: json['user_id'] as String,
      plan: json['plan'] as String,
      status: json['status'] as String,
      startDate: DateTime.parse(json['start_date'] as String),
      endDate: DateTime.parse(json['end_date'] as String),
      price: (json['price'] as num).toDouble(),
      currency: json['currency'] as String,
      paymentHistory: (json['payment_history'] as List<dynamic>?)
          ?.map((e) => Payment.fromJson(e as Map<String, dynamic>))
          .toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'user_id': userId,
      'plan': plan,
      'status': status,
      'start_date': startDate.toIso8601String(),
      'end_date': endDate.toIso8601String(),
      'price': price,
      'currency': currency,
      'payment_history': paymentHistory?.map((e) => e.toJson()).toList(),
    };
  }

  bool get isActive => status == 'active' && DateTime.now().isBefore(endDate);
  bool get isExpired => DateTime.now().isAfter(endDate);
}

class Payment {
  final String id;
  final String subscriptionId;
  final double amount;
  final String currency;
  final String status;
  final DateTime paymentDate;
  final String? paymentMethod;

  Payment({
    required this.id,
    required this.subscriptionId,
    required this.amount,
    required this.currency,
    required this.status,
    required this.paymentDate,
    this.paymentMethod,
  });

  factory Payment.fromJson(Map<String, dynamic> json) {
    return Payment(
      id: json['id'] as String,
      subscriptionId: json['subscription_id'] as String,
      amount: (json['amount'] as num).toDouble(),
      currency: json['currency'] as String,
      status: json['status'] as String,
      paymentDate: DateTime.parse(json['payment_date'] as String),
      paymentMethod: json['payment_method'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'subscription_id': subscriptionId,
      'amount': amount,
      'currency': currency,
      'status': status,
      'payment_date': paymentDate.toIso8601String(),
      'payment_method': paymentMethod,
    };
  }
}
