import 'package:flutter/material.dart';
import 'package:get/get.dart';
import '../../controllers/alert_controller.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/constants/app_constants.dart';

class AlertDetailScreen extends StatefulWidget {
  const AlertDetailScreen({super.key});

  @override
  State<AlertDetailScreen> createState() => _AlertDetailScreenState();
}

class _AlertDetailScreenState extends State<AlertDetailScreen> {
  late final AlertController _alertController;
  final RxBool _isExpanded = false.obs;

  @override
  void initState() {
    super.initState();
    _alertController = Get.put(AlertController(), tag: 'detail');
    WidgetsBinding.instance.addPostFrameCallback((_) {
      _loadData();
    });
  }

  Future<void> _loadData() async {
    final alertId = Get.parameters['id'];
    if (alertId != null) {
      await _alertController.loadAlert(alertId);
      await _alertController.loadActions(alertId);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Alert Details'),
        actions: [
          Obx(() {
            final alert = _alertController.currentAlert.value;
            if (alert == null || alert.status == AppConstants.alertStatusCompleted) {
              return const SizedBox.shrink();
            }
            return TextButton(
              onPressed: () => _markAsCompleted(),
              child: const Text('Mark as Done'),
            );
          }),
        ],
      ),
      body: Obx(() {
        final alert = _alertController.currentAlert.value;
        if (alert == null) {
          return const Center(child: CircularProgressIndicator());
        }

        return SingleChildScrollView(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildAlertHeader(context, alert),
              const SizedBox(height: 16),
              _buildAlertDescription(context, alert),
              const SizedBox(height: 16),
              _buildActionsSection(context, alert),
              const SizedBox(height: 16),
              _buildCommentsSection(context, alert),
            ],
          ),
        );
      }),
    );
  }

  Widget _buildAlertHeader(BuildContext context, dynamic alert) {
    final color = _getAlertColor(alert.type);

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
                    color: color.withOpacity(0.1),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Icon(
                    _getAlertIcon(alert.type),
                    color: color,
                    size: 32,
                  ),
                ),
                const SizedBox(width: 16),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        _getAlertTypeLabel(alert.type),
                        style: TextStyle(
                          fontSize: 12,
                          color: color,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                      const SizedBox(height: 4),
                      Text(
                        alert.title,
                        style: Theme.of(context).textTheme.titleLarge,
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const SizedBox(height: 16),
            Row(
              children: [
                _StatusChip(
                  status: alert.status,
                  priority: alert.priority,
                ),
                const SizedBox(width: 12),
                Icon(
                  Icons.access_time,
                  size: 16,
                  color: AppColors.textSecondary,
                ),
                const SizedBox(width: 4),
                Text(
                  _formatDate(alert.createdAt),
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildAlertDescription(BuildContext context, dynamic alert) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Description',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            const SizedBox(height: 12),
            Text(
              alert.description,
              style: Theme.of(context).textTheme.bodyMedium,
            ),
            if (alert.dueDate != null) ...[
              const SizedBox(height: 16),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: _isOverdue(alert.dueDate!)
                      ? AppColors.danger.withOpacity(0.1)
                      : AppColors.warning.withOpacity(0.1),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(
                    color: _isOverdue(alert.dueDate!)
                        ? AppColors.danger.withOpacity(0.3)
                        : AppColors.warning.withOpacity(0.3),
                  ),
                ),
                child: Row(
                  children: [
                    Icon(
                      Icons.event,
                      color: _isOverdue(alert.dueDate!)
                          ? AppColors.danger
                          : AppColors.warning,
                    ),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        'Due: ${_formatFullDate(alert.dueDate!)}',
                        style: TextStyle(
                          color: _isOverdue(alert.dueDate!)
                              ? AppColors.danger
                              : AppColors.warning,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildActionsSection(BuildContext context, dynamic alert) {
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
                  'Recommended Actions',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                Text(
                  '${_alertController.actions.where((a) => a.isCompleted).length} / ${_alertController.actions.length}',
                  style: Theme.of(context).textTheme.bodySmall,
                ),
              ],
            ),
            const SizedBox(height: 16),
            Obx(() {
              if (_alertController.isLoadingActions.value) {
                return const Center(child: CircularProgressIndicator());
              }

              if (_alertController.actions.isEmpty) {
                return Center(
                  child: Padding(
                    padding: const EdgeInsets.all(24),
                    child: Text(
                      'No recommended actions',
                      style: Theme.of(context).textTheme.bodyMedium,
                    ),
                  ),
                );
              }

              return Column(
                children: _alertController.actions.map((action) {
                  return _ActionItem(
                    action: action,
                    onToggle: () {
                      final newStatus = action.isCompleted
                          ? AppConstants.actionStatusPending
                          : AppConstants.actionStatusCompleted;
                      _alertController.updateActionStatus(action.id, newStatus);
                    },
                  );
                }).toList(),
              );
            }),
          ],
        ),
      ),
    );
  }

  Widget _buildCommentsSection(BuildContext context, dynamic alert) {
    final commentController = TextEditingController();

    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Comments',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            const SizedBox(height: 16),
            TextField(
              controller: commentController,
              maxLines: 3,
              decoration: InputDecoration(
                hintText: 'Add a comment...',
                border: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(8),
                ),
              ),
            ),
            const SizedBox(height: 12),
            Row(
              mainAxisAlignment: MainAxisAlignment.end,
              children: [
                TextButton.icon(
                  onPressed: () {
                    if (commentController.text.trim().isNotEmpty) {
                      _alertController.addComment(alert.id, commentController.text.trim());
                      commentController.clear();
                    }
                  },
                  icon: const Icon(Icons.send),
                  label: const Text('Send'),
                ),
              ],
            ),
            if (alert.comments != null && alert.comments.isNotEmpty) ...[
              const SizedBox(height: 16),
              const Divider(),
              const SizedBox(height: 16),
              ...alert.comments!.map((comment) => _CommentItem(comment: comment)),
            ],
          ],
        ),
      ),
    );
  }

  Future<void> _markAsCompleted() async {
    final confirmed = await Get.dialog<bool>(
      AlertDialog(
        title: const Text('Mark as Completed'),
        content: const Text('Are you sure you want to mark this alert as completed?'),
        actions: [
          TextButton(
            onPressed: () => Get.back(result: false),
            child: const Text('Cancel'),
          ),
          TextButton(
            onPressed: () => Get.back(result: true),
            child: const Text('Confirm'),
          ),
        ],
      ),
    );

    if (confirmed == true) {
      await _alertController.updateAlertStatus(
        _alertController.currentAlert.value!.id,
        AppConstants.alertStatusCompleted,
      );
      Get.back();
    }
  }

  Color _getAlertColor(String type) {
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

  String _getAlertTypeLabel(String type) {
    switch (type) {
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

  bool _isOverdue(DateTime dueDate) {
    return DateTime.now().isAfter(dueDate);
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

  String _formatFullDate(DateTime date) {
    return '${date.day}/${date.month}/${date.year} ${date.hour.toString().padLeft(2, '0')}:${date.minute.toString().padLeft(2, '0')}';
  }
}

class _StatusChip extends StatelessWidget {
  final String status;
  final String priority;

  const _StatusChip({
    required this.status,
    required this.priority,
  });

  @override
  Widget build(BuildContext context) {
    Color color;
    String label;

    switch (status) {
      case AppConstants.alertStatusActive:
        color = AppColors.danger;
        label = 'Active';
        break;
      case AppConstants.alertStatusCompleted:
        color = AppColors.success;
        label = 'Completed';
        break;
      case AppConstants.alertStatusClosed:
        color = AppColors.neutral;
        label = 'Closed';
        break;
      default:
        color = AppColors.neutral;
        label = 'Unknown';
    }

    if (priority == 'high' && status == AppConstants.alertStatusActive) {
      label = 'High Priority';
    }

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (priority == 'high' && status == AppConstants.alertStatusActive) ...[
            Icon(Icons.priority_high, size: 14, color: color),
            const SizedBox(width: 4),
          ],
          Text(
            label,
            style: TextStyle(
              fontSize: 12,
              color: color,
              fontWeight: FontWeight.w600,
            ),
          ),
        ],
      ),
    );
  }
}

class _ActionItem extends StatelessWidget {
  final dynamic action;
  final VoidCallback onToggle;

  const _ActionItem({
    required this.action,
    required this.onToggle,
  });

  @override
  Widget build(BuildContext context) {
    final isOverdue = !action.isCompleted && DateTime.now().isAfter(action.deadline);

    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: action.isCompleted
            ? AppColors.success.withOpacity(0.05)
            : isOverdue
                ? AppColors.danger.withOpacity(0.05)
                : null,
        border: Border.all(
          color: action.isCompleted
              ? AppColors.success.withOpacity(0.3)
              : isOverdue
                  ? AppColors.danger.withOpacity(0.3)
                  : Theme.of(context).dividerColor,
        ),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Checkbox(
            value: action.isCompleted,
            onChanged: (_) => onToggle(),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  action.title,
                  style: Theme.of(context).textTheme.titleSmall?.copyWith(
                        decoration: action.isCompleted
                            ? TextDecoration.lineThrough
                            : null,
                      ),
                ),
                const SizedBox(height: 4),
                Text(
                  action.description,
                  style: Theme.of(context).textTheme.bodySmall,
                ),
                const SizedBox(height: 8),
                Row(
                  children: [
                    Icon(
                      Icons.access_time,
                      size: 12,
                      color: isOverdue ? AppColors.danger : AppColors.textSecondary,
                    ),
                    const SizedBox(width: 4),
                    Text(
                      'Due: ${_formatDate(action.deadline)}',
                      style: Theme.of(context).textTheme.bodySmall?.copyWith(
                            color: isOverdue ? AppColors.danger : null,
                          ),
                    ),
                    const SizedBox(width: 12),
                    _PriorityChip(priority: action.priority),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  String _formatDate(DateTime date) {
    return '${date.day}/${date.month}/${date.year}';
  }
}

class _PriorityChip extends StatelessWidget {
  final String priority;

  const _PriorityChip({required this.priority});

  @override
  Widget build(BuildContext context) {
    Color color;
    switch (priority) {
      case 'high':
        color = AppColors.danger;
        break;
      case 'medium':
        color = AppColors.warning;
        break;
      case 'low':
        color = AppColors.success;
        break;
      default:
        color = AppColors.neutral;
    }

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
      decoration: BoxDecoration(
        color: color.withOpacity(0.1),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Text(
        priority.toUpperCase(),
        style: TextStyle(
          fontSize: 10,
          color: color,
          fontWeight: FontWeight.w600,
        ),
      ),
    );
  }
}

class _CommentItem extends StatelessWidget {
  final dynamic comment;

  const _CommentItem({required this.comment});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 16),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          CircleAvatar(
            radius: 16,
            child: Text(
              comment.userName[0].toUpperCase(),
              style: const TextStyle(fontSize: 12),
            ),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Text(
                      comment.userName,
                      style: Theme.of(context).textTheme.titleSmall,
                    ),
                    const SizedBox(width: 8),
                    Text(
                      _formatDate(comment.createdAt),
                      style: Theme.of(context).textTheme.bodySmall,
                    ),
                  ],
                ),
                const SizedBox(height: 4),
                Text(
                  comment.content,
                  style: Theme.of(context).textTheme.bodyMedium,
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  String _formatDate(DateTime date) {
    final now = DateTime.now();
    final difference = now.difference(date);

    if (difference.inDays > 0) {
      return '${difference.inDays}d ago';
    } else if (difference.inHours > 0) {
      return '${difference.inHours}h ago';
    } else {
      return '${difference.inMinutes}m ago';
    }
  }
}
