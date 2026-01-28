import 'package:flutter/material.dart';
import 'package:get/get.dart';
import '../../controllers/establishment_controller.dart';
import '../../controllers/alert_controller.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/constants/app_constants.dart';

class EstablishmentDetailScreen extends StatefulWidget {
  const EstablishmentDetailScreen({super.key});

  @override
  State<EstablishmentDetailScreen> createState() => _EstablishmentDetailScreenState();
}

class _EstablishmentDetailScreenState extends State<EstablishmentDetailScreen> {
  final EstablishmentController _establishmentController = Get.find<EstablishmentController>();
  late final AlertController _alertController;

  @override
  void initState() {
    super.initState();
    _alertController = Get.put(AlertController(), tag: 'detail');
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _loadData();
    });
  }

  Future<void> _loadData() async {
    final establishment = _establishmentController.currentEstablishment.value;
    if (establishment != null) {
      await _establishmentController.loadEstablishment(establishment.id);
      await _alertController.loadAlerts(establishment.id);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Establishment Details'),
        actions: [
          IconButton(
            icon: const Icon(Icons.edit_outlined),
            onPressed: () {
              final establishment = _establishmentController.currentEstablishment.value;
              if (establishment != null) {
                Get.toNamed('/establishment/${establishment.id}/edit');
              }
            },
          ),
        ],
      ),
      body: Obx(() {
        final establishment = _establishmentController.currentEstablishment.value;
        if (establishment == null) {
          return const Center(child: CircularProgressIndicator());
        }

        return SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildHeaderCard(context, establishment),
              const SizedBox(height: 16),
              _buildStatsCard(context, establishment),
              const SizedBox(height: 16),
              _buildRisksSection(context),
              const SizedBox(height: 16),
              _buildAlertsSection(context),
            ],
          ),
        );
      }),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => Get.toNamed('/alerts/${_establishmentController.currentEstablishment.value?.id}'),
        icon: const Icon(Icons.notifications_active),
        label: const Text('View All Alerts'),
      ),
    );
  }

  Widget _buildHeaderCard(BuildContext context, dynamic establishment) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: AppColors.primary.withOpacity(0.1),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Icon(
                    Icons.store,
                    color: AppColors.primary,
                    size: 32,
                  ),
                ),
                const SizedBox(width: 16),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        establishment.name,
                        style: Theme.of(context).textTheme.titleLarge,
                      ),
                      const SizedBox(height: 4),
                      Text(
                        establishment.address,
                        style: Theme.of(context).textTheme.bodyMedium,
                      ),
                    ],
                  ),
                ),
              ],
            ),
            if (establishment.description != null && establishment.description.isNotEmpty) ...[
              const SizedBox(height: 16),
              Text(
                establishment.description,
                style: Theme.of(context).textTheme.bodyMedium,
              ),
            ],
            if (establishment.licenses != null && establishment.licenses.isNotEmpty) ...[
              const SizedBox(height: 16),
              Text(
                'Licenses',
                style: Theme.of(context).textTheme.titleMedium,
              ),
              const SizedBox(height: 8),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: establishment.licenses.map<Widget>((license) {
                  return Chip(
                    label: Text(license),
                    avatar: const Icon(Icons.verified, size: 16),
                  );
                }).toList(),
              ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildStatsCard(BuildContext context, dynamic establishment) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(
          children: [
            Expanded(
              child: _StatItem(
                icon: Icons.warning_amber_rounded,
                label: 'Active Risks',
                value: establishment.activeAlertsCount.toString(),
                color: AppColors.danger,
              ),
            ),
            const SizedBox(width: 16),
            Expanded(
              child: _StatItem(
                icon: Icons.pending_actions,
                label: 'Pending Actions',
                value: establishment.pendingActionsCount.toString(),
                color: AppColors.warning,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildRisksSection(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'Risk Categories',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
              ],
            ),
            const SizedBox(height: 16),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: [
                _RiskChip(
                  label: 'Regulatory',
                  icon: Icons.gavel,
                  color: AppColors.danger,
                ),
                _RiskChip(
                  label: 'Financial',
                  icon: Icons.account_balance,
                  color: AppColors.warning,
                ),
                _RiskChip(
                  label: 'Supply',
                  icon: Icons.local_shipping,
                  color: AppColors.primary,
                ),
                _RiskChip(
                  label: 'Reputation',
                  icon: Icons.star,
                  color: AppColors.success,
                ),
                _RiskChip(
                  label: 'License',
                  icon: Icons.verified_user,
                  color: Colors.purple,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildAlertsSection(BuildContext context) {
    return Obx(() {
      if (_alertController.isLoading.value) {
        return const Card(
          child: Padding(
            padding: EdgeInsets.all(32),
            child: Center(child: CircularProgressIndicator()),
          ),
        );
      }

      final alerts = _alertController.filteredAlerts.take(5).toList();

      return Card(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    'Recent Alerts',
                    style: Theme.of(context).textTheme.titleMedium,
                  ),
                  if (_alertController.alerts.isNotEmpty)
                    TextButton(
                      onPressed: () {
                        Get.toNamed('/alerts/${establishmentController.currentEstablishment.value?.id}');
                      },
                      child: const Text('View All'),
                    ),
                ],
              ),
              const SizedBox(height: 16),
              if (alerts.isEmpty)
                Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: Column(
                      children: [
                        Icon(
                          Icons.check_circle_outline,
                          size: 48,
                          color: AppColors.success,
                        ),
                        const SizedBox(height: 8),
                        Text(
                          'No active alerts',
                          style: Theme.of(context).textTheme.bodyMedium,
                        ),
                      ],
                    ),
                  ),
                )
              else
                ...alerts.map((alert) => _AlertListItem(alert: alert)),
            ],
          ),
        ),
      );
    });
  }
}

class _StatItem extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;
  final Color color;

  const _StatItem({
    required this.icon,
    required this.label,
    required this.value,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Column(
        children: [
          Icon(icon, color: color, size: 32),
          const SizedBox(height: 8),
          Text(
            value,
            style: TextStyle(
              fontSize: 24,
              fontWeight: FontWeight.bold,
              color: color,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            label,
            style: Theme.of(context).textTheme.bodySmall,
            textAlign: TextAlign.center,
          ),
        ],
      ),
    );
  }
}

class _RiskChip extends StatelessWidget {
  final String label;
  final IconData icon;
  final Color color;

  const _RiskChip({
    required this.label,
    required this.icon,
    required this.color,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: color.withOpacity(0.3)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 16, color: color),
          const SizedBox(width: 6),
          Text(
            label,
            style: TextStyle(
              fontSize: 12,
              color: color,
              fontWeight: FontWeight.w500,
            ),
          ),
        ],
      ),
    );
  }
}

class _AlertListItem extends StatelessWidget {
  final dynamic alert;

  const _AlertListItem({required this.alert});

  @override
  Widget build(BuildContext context) {
    Color getAlertColor(String type) {
      switch (type) {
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

    final color = getAlertColor(alert.type);

    return InkWell(
      onTap: () {
        Get.toNamed('/alert/${alert.id}');
      },
      borderRadius: BorderRadius.circular(8),
      child: Container(
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(
          border: Border(
            bottom: BorderSide(
              color: Theme.of(context).dividerColor,
            ),
          ),
        ),
        child: Row(
          children: [
            Container(
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(
                color: color.withOpacity(0.1),
                borderRadius: BorderRadius.circular(8),
              ),
              child: Icon(
                _getAlertIcon(alert.type),
                color: color,
                size: 20,
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    alert.title,
                    style: Theme.of(context).textTheme.titleSmall,
                  ),
                  const SizedBox(height: 4),
                  Text(
                    _formatDate(alert.createdAt),
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            ),
            if (!alert.isRead)
              Container(
                width: 8,
                height: 8,
                decoration: BoxDecoration(
                  color: AppColors.primary,
                  shape: BoxShape.circle,
                ),
              ),
          ],
        ),
      ),
    );
  }

  IconData _getAlertIcon(String type) {
    switch (type) {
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

  String _formatDate(DateTime date) {
    final now = DateTime.now();
    final difference = now.difference(date);

    if (difference.inDays > 0) {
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
