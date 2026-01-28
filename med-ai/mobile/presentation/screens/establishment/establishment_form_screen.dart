import 'package:flutter/material.dart';
import 'package:get/get.dart';
import '../../controllers/establishment_controller.dart';
import '../../../core/constants/app_constants.dart';

class EstablishmentFormScreen extends StatefulWidget {
  const EstablishmentFormScreen({super.key});

  @override
  State<EstablishmentFormScreen> createState() => _EstablishmentFormScreenState();
}

class _EstablishmentFormScreenState extends State<EstablishmentFormScreen> {
  final EstablishmentController _controller = Get.find<EstablishmentController>();
  final _formKey = GlobalKey<FormState>();
  final _nameController = TextEditingController();
  final _addressController = TextEditingController();
  final _phoneController = TextEditingController();
  final _descriptionController = TextEditingController();
  final RxList<String> licenses = <String>[].obs;
  final RxBool isEditing = false.obs;

  @override
  void initState() {
    super.initState();
    _checkIfEditing();
  }

  void _checkIfEditing() {
    final establishment = _controller.currentEstablishment.value;
    if (establishment != null) {
      isEditing.value = true;
      _nameController.text = establishment.name;
      _addressController.text = establishment.address;
      _phoneController.text = establishment.phone ?? '';
      _descriptionController.text = establishment.description ?? '';
      if (establishment.licenses != null) {
        licenses.assignAll(establishment.licenses!);
      }
    }
  }

  @override
  void dispose() {
    _nameController.dispose();
    _addressController.dispose();
    _phoneController.dispose();
    _descriptionController.dispose();
    super.dispose();
  }

  Future<void> _handleSave() async {
    if (_formKey.currentState!.validate()) {
      final data = {
        'name': _nameController.text.trim(),
        'address': _addressController.text.trim(),
        'phone': _phoneController.text.trim().isEmpty ? null : _phoneController.text.trim(),
        'description': _descriptionController.text.trim().isEmpty ? null : _descriptionController.text.trim(),
        'licenses': licenses.toList(),
      };

      try {
        if (isEditing.value) {
          await _controller.updateEstablishment(_controller.currentEstablishment!.id, data);
        } else {
          await _controller.createEstablishment(data);
        }
      } catch (e) {
      }
    }
  }

  void _showAddLicenseDialog() {
    final licenseController = TextEditingController();

    Get.dialog(
      AlertDialog(
        title: const Text('Add License'),
        content: TextField(
          controller: licenseController,
          decoration: const InputDecoration(
            labelText: 'License Number / Type',
            hintText: 'e.g., Alcohol License #12345',
          ),
          autofocus: true,
        ),
        actions: [
          TextButton(
            onPressed: () => Get.back(),
            child: const Text('Cancel'),
          ),
          TextButton(
            onPressed: () {
              final license = licenseController.text.trim();
              if (license.isNotEmpty) {
                licenses.add(license);
                Get.back();
              }
            },
            child: const Text('Add'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Obx(() => Text(isEditing.value ? 'Edit Establishment' : 'Add Establishment')),
      ),
      body: Form(
        key: _formKey,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            TextFormField(
              controller: _nameController,
              textCapitalization: TextCapitalization.words,
              decoration: const InputDecoration(
                labelText: 'Name',
                prefixIcon: Icon(Icons.store),
                hintText: 'e.g., Downtown Lounge Bar',
              ),
              validator: (value) {
                if (value == null || value.trim().isEmpty) {
                  return 'Please enter a name';
                }
                return null;
              },
            ),
            const SizedBox(height: 16),
            TextFormField(
              controller: _addressController,
              textCapitalization: TextCapitalization.sentences,
              maxLines: 2,
              decoration: const InputDecoration(
                labelText: 'Address',
                prefixIcon: Icon(Icons.location_on_outlined),
                hintText: 'e.g., 123 Main St, Moscow, Russia',
              ),
              validator: (value) {
                if (value == null || value.trim().isEmpty) {
                  return 'Please enter an address';
                }
                return null;
              },
            ),
            const SizedBox(height: 16),
            TextFormField(
              controller: _phoneController,
              keyboardType: TextInputType.phone,
              decoration: const InputDecoration(
                labelText: 'Phone (optional)',
                prefixIcon: Icon(Icons.phone_outlined),
                hintText: '+7 (XXX) XXX-XX-XX',
              ),
            ),
            const SizedBox(height: 16),
            TextFormField(
              controller: _descriptionController,
              maxLines: 3,
              decoration: const InputDecoration(
                labelText: 'Description (optional)',
                prefixIcon: Icon(Icons.description_outlined),
                hintText: 'Brief description of your establishment',
              ),
            ),
            const SizedBox(height: 24),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'Licenses',
                  style: Theme.of(context).textTheme.titleMedium,
                ),
                OutlinedButton.icon(
                  onPressed: _showAddLicenseDialog,
                  icon: const Icon(Icons.add, size: 18),
                  label: const Text('Add'),
                ),
              ],
            ),
            const SizedBox(height: 12),
            Obx(
              () => licenses.isEmpty
                  ? Container(
                      padding: const EdgeInsets.all(24),
                      decoration: BoxDecoration(
                        color: Theme.of(context).colorScheme.surface,
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: Center(
                        child: Text(
                          'No licenses added yet',
                          style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                                color: Theme.of(context).colorScheme.onSurface.withOpacity(0.6),
                              ),
                        ),
                      ),
                    )
                  : Wrap(
                      spacing: 8,
                      runSpacing: 8,
                      children: licenses.map((license) {
                        return Chip(
                          label: Text(license),
                          avatar: const Icon(Icons.verified, size: 16),
                          deleteIcon: const Icon(Icons.close, size: 16),
                          onDeleted: () {
                            licenses.remove(license);
                          },
                        );
                      }).toList(),
                    ),
            ),
            const SizedBox(height: 32),
            Obx(
              () => ElevatedButton(
                onPressed: _controller.isLoading.value ? null : _handleSave,
                child: _controller.isLoading.value
                    ? const SizedBox(
                        height: 20,
                        width: 20,
                        child: CircularProgressIndicator(
                          strokeWidth: 2,
                          valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                        ),
                      )
                    : const Text('Save'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
