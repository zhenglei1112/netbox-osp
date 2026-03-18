from django.urls import path
from netbox.views.generic import ObjectChangeLogView
from . import models, views

urlpatterns = [
    # OSPCable
    path('osp-cables/', views.OSPCableListView.as_view(), name='ospcable_list'),
    path('osp-cables/add/', views.OSPCableEditView.as_view(), name='ospcable_add'),
    path('osp-cables/import/', views.OSPCableBulkImportView.as_view(), name='ospcable_bulk_import'),
    path('osp-cables/bulk-import/', views.OSPCableBulkImportView.as_view(), name='ospcable_import'),
    path('osp-cables/<int:pk>/', views.OSPCableView.as_view(), name='ospcable'),
    path('osp-cables/<int:pk>/edit/', views.OSPCableEditView.as_view(), name='ospcable_edit'),
    path('osp-cables/<int:pk>/delete/', views.OSPCableDeleteView.as_view(), name='ospcable_delete'),
    path('osp-cables/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='ospcable_changelog', kwargs={'model': models.OSPCable}),

    # FiberStrand
    path('fiber-strands/', views.FiberStrandListView.as_view(), name='fiberstrand_list'),
    path('fiber-strands/add/', views.FiberStrandEditView.as_view(), name='fiberstrand_add'),
    path('fiber-strands/import/', views.FiberStrandBulkImportView.as_view(), name='fiberstrand_bulk_import'),
    path('fiber-strands/bulk-import/', views.FiberStrandBulkImportView.as_view(), name='fiberstrand_import'),
    path('fiber-strands/<int:pk>/', views.FiberStrandView.as_view(), name='fiberstrand'),
    path('fiber-strands/<int:pk>/edit/', views.FiberStrandEditView.as_view(), name='fiberstrand_edit'),
    path('fiber-strands/<int:pk>/delete/', views.FiberStrandDeleteView.as_view(), name='fiberstrand_delete'),
    path('fiber-strands/<int:pk>/changelog/', ObjectChangeLogView.as_view(), name='fiberstrand_changelog', kwargs={'model': models.FiberStrand}),
]
