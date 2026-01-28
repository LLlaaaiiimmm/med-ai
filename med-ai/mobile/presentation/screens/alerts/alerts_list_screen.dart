import 'package:flutter/material.dart';
import 'package:get/get.dart';
import '../../controllers/alert_controller.dart';
import '../../controllers/establishment_controller.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/constants/app_constants.dart';

class AlertsListScreen extends StatefulWidget {
  const AlertsListScreen({super.key});

  @override
  State<AlertsListScreen> createState() => _AlertsListScreenState();
}

class _AlertsListScreenState extends State<AlertsListScreen> {
  final EstablishmentController _establishmentController = Get.find<EstablishmentController>();
  late final AlertController _alertController;

  @override
  void initState() {
    super.initState();
    _alertController = Get.put(AlertController(), tag: 'list');
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _loadAlerts();
    });
  }

  Future<void> _loadAlerts() async {
    final establishment = _establishmentController.currentEstablishment.value;
    if (establishment != null) {
      await _alertController.loadAlerts(establishment.id);
    }
  }

  void _showFilterDialog() {
    Get.dialog(
      AlertDialog(
        title: const Text('Filter Alerts'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text('Status'),
            const SizedBox(height: 8),
            Obx(
              () => Wrap(
                spacing: 8,
                children: [
                  FilterChip(
                    label: const Text('All'),
                    selected: _alertController.filterStatus.value == 'all',
                    onSelected: (selected) {
                      _alertController.filterStatus.value = 'all';
                    },
                  ),
                  FilterChip(
                    label: const Text('Active'),
                    selected: _alertController.filterStatus.value == AppConstants.alertStatusActive,
                    onSelected: (selected) {
                      _alertController.filterStatus.value = AppConstants.alertStatusActive;
                    },
                  ),
                  FilterChip(
                    label: const Text('Completed'),
                    selected: _alertController.filterStatus.value == AppConstants.alertStatusCompleted,
                    onSelected: (selected) {
                      _alertController.filterStatus.value = AppConstants.alertStatusCompleted;
                    },
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),
            const Text('Risk Type'),
            const SizedBox(height: 8),
            Obx(
              () => Wrap(
                spacing: 8,
                children: [
                  FilterChip(
                    label: const Text('All'),
                    selected: _alertController.filterType.value.isEmpty,
                    onSelected: (selected) {
                      _alertController.filterType.value = '';
                    },
                  ),
                  FilterChip(
                    label: const Text('Regulatory'),
                    selected: _alertController.filterType.value == AppConstants.riskRegulatory,
                    onSelected: (selected) {
                      _alertController.filterType.value = AppConstants.riskRegulatory;
                    },
                  ),
                  FilterChip(
                    label: const Text('Financial'),
                    selected: _alertController.filterType.value == AppConstants.riskFinancial,
                    onSelected: (selected) {
                      _alertController.filterType.value = AppConstants.riskFinancial;
                    },
                  ),
                  FilterChip(
                    label: const Text('Supply'),
                    selected: _alertController.filterType.value == AppConstants.riskSupply,
                    onSelected: (selected) {
                      _alertController.filterType.value = AppConstants.riskSupply;
                    },
                  ),
                ],
              ),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () {
              _alertController.clearFilters();
              Get.back();
            },
            child: const Text('Clear'),
          ),
          TextButton(
            onPressed: () => Get.back(),
            child: const Text('Apply'),
          ),
        ],
      ),
    );
  }

  void _showSortDialog() {
    Get.dialog(
      AlertDialog(
        title: const Text('Sort By'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Obx(
              () => RadioListTile<String>(
                title: const Text('Date (Newest First)'),
                value: 'date',
                groupValue: _alertController.sortBy.value,
                onChanged: (value) {
                  _alertController.sortBy.value = value!;
                  Get.back();
                },
              ),
            ),
            Obx(
              () => RadioListTile<String>(
                title: const Text('Priority'),
                value: 'priority',
                groupValue: _alertController.sortBy.value,
                onChanged: (value) {
                  _alertController.sortBy.value = value!;
                  Get.back();
                },
              ),
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Alerts'),
        actions: [
          IconButton(
            icon: const Icon(Icons.sort),
            onPressed: _showSortDialog,
            tooltip: 'Sort',
          ),
          IconButton(
            icon: const Icon(Icons.filter_list),
            onPressed: _showFilterDialog,
            tooltip: 'Filter',
          ),
        ],
      ),
      body: Obx(() {
        if (_alertController.isLoading.value) {
          return const Center(child: CircularProgressIndicator());
        }

        final alerts = _alertController.filteredAlerts;

        if (alerts.isEmpty) {
          return Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(
                  Icons.check_circle_outline,
                  size: 64,
                  color: AppColors.success,
                ),
                const SizedBox(height: 16),
                Text(
                  'No alerts found',
                  style: Theme.of(context).textTheme.titleLarge,
                ),
                const SizedBox(height: 8),
                Text(
                  'Try adjusting your filters',
                  style: Theme.of(context).textTheme.bodyMedium,
                ),
              ],
            ),
          );
        }

        return RefreshIndicator(
          onRefresh: _loadAlerts,
          child: ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: alerts.length,
            itemBuilder: (context, index) {
              return Padding(
                padding: const EdgeInsets.only(bottom: 12),
                child: _AlertCard(
                  alert: alerts[index],
                  onTap: () {
                    Get.toNamed('/alert/${alerts[index].id}');
                  },
                ),
              );
            },
          ),
        );
      }),
    );
  }
}

class _AlertCard extends StatelessWidget {
  final dynamic alert;
  final VoidCallback onTap;

  const _AlertCard({
    required this.alert,
    required this.onTap,
  });

  Color _getAlertColor() {
    switch (alert.type) {
      case AppConstants.riskRegulatory:
        return AppColors.danger;
      case AppConstants.riskFinancial:
        return AppColors.warning;
      case AppConstants.riskSupply:
        return AppColors.primary;
      case AppConstants.riskReputation:
        return AppColors.success;
      case AppConstants.riskLicense:
        return Colors.purple;
      default:
        return AppColors.neutral;
    }
  }

  String _getAlertTypeLabel() {
    switch (alert.type) {
      case AppConstants.riskRegulatory:
        return 'Regulatory';
      case AppConstants.riskFinancial:
        return 'Financial';
      case AppConstants.riskSupply:
        return 'Supply';
      case AppConstants.riskReputation:
        return 'Reputation';
      case AppConstants.riskLicense:
        return 'License';
      default:
        return 'Other';
    }
  }

  IconData _getAlertIcon() {
    switch (alert.type) {
      case AppConstants.riskRegulatory:
        return Icons.gavel;
      case AppConstants.riskFinancial:
        return Icons.account_balance;
      case AppConstants.riskSupply:
        return Icons.local_shipping;
      case AppConstants.riskReputation:
        return Icons.star;
      case AppConstants.riskLicense:
        return Icons.verified_user;
      default:
        return Icons.warning;
    }
  }

  Color _getStatusColor() {
    switch (alert.status) {
      case AppConstants.alertStatusActive:
        return AppColors.danger;
      case AppConstants.alertStatusCompleted:
        return AppColors.success;
      case AppConstants.alertStatusClosed:
        return AppColors.neutral;
      default:
        return AppColors.neutral;
    }
  }

  String _getStatusLabel() {
    switch (alert.status) {
      case AppConstants.alertStatusActive:
        return 'Active';
      case AppConstants.alertStatusCompleted:
        return 'Completed';
      case AppConstants.alertStatusClosed:
        return 'Closed';
      default:
        return 'Unknown';
    }
  }

  @override
  Widget build(BuildContext context) {
    final alertColor = _getAlertColor();
    final statusColor = _getStatusColor();

    return Card(
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: alertColor.withOpacity(0.1),
                  borderRadius: BorderRadius.circular(12),
                ),
                child: Icon(
                  _getAlertIcon(),
                  color: alertColor,
                  size: 24,
                ),
              ),
              const SizedBox(width: 16),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Text(
                          _getAlertTypeLabel(),
                          style: TextStyle(
                            fontSize: 12,
                            color: alertColor,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                        const SizedBox(width: 8),
                        if (!alert.isRead)
                          Container(
                            width: 6,
                            height: 6,
                            decoration: BoxDecoration(
                              color: AppColors.primary,
                              shape: BoxShape.circle,
                            ),
                          ),
                      ],
                    ),
                    const SizedBox(height: 4),
                    Text(
                      alert.title,
                      style: Theme.of(context).textTheme.titleMedium,
                    ),
                    const SizedBox(height: 4),
                    Text(
                      _formatDate(alert.createdAt),
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 12),
              Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                    decoration: BoxDecoration(
                      color: statusColor.withOpacity(0.1),
                      borderRadius: BorderRadius.circular(12),
                    ),
                    child: Text(
                      _getStatusLabel(),
                      style: TextStyle(
                        fontSize: 12,
                        color: statusColor,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  if (alert.priority == 'high') ...[
                    const SizedBox(height: 8),
                    Icon(
                      Icons.priority_high,
                      color: AppColors.danger,
                      size: 20,
                    ),
                  ],
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  String _formatDate(DateTime date) {
    final now = DateTime.now();
    final difference = now.difference(date);

    if (difference.inDays > 7) {
      return '${date.day}/${date.month}/${date.year}';
    } else if (difference.inDays > 0) {
      return '${difference.inDays}d ago';
    } else if (difference.inHours > 0) {
      return '${difference.inHours}h ago';
    } else if (difference.inMinutes > 0) {
      return '${difference.inMinutes}m ago';
    } else {
      return 'Just now';
    }
  }
}
