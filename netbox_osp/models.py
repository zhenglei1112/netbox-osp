from django.db import models
from netbox.models import NetBoxModel
from .constants import FiberColorChoices, FiberStrandStatusChoices

class OSPCable(NetBoxModel):
    name = models.CharField(max_length=100, unique=True, verbose_name="光缆名称/编号")
    fiber_count = models.PositiveIntegerField(verbose_name="总芯数")
    length = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="物理长度(米)")
    
    class Meta:
        ordering = ['name']
        verbose_name = "OSP 光缆"
        verbose_name_plural = "OSP 光缆"

    def __str__(self):
        return f"{self.name} ({self.fiber_count}F)"

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('plugins:netbox_osp:ospcable', args=[self.pk])

class FiberStrand(NetBoxModel):
    cable = models.ForeignKey(
        to=OSPCable,
        on_delete=models.CASCADE,
        related_name='strands',
        verbose_name="所属光缆"
    )
    number = models.PositiveIntegerField(verbose_name="芯号")
    tube_color = models.CharField(max_length=20, choices=FiberColorChoices, verbose_name="束管颜色")
    fiber_color = models.CharField(max_length=20, choices=FiberColorChoices, verbose_name="纤芯颜色")
    
    status = models.CharField(
        max_length=30, 
        choices=FiberStrandStatusChoices,
        default='available',
        verbose_name="状态"
    )

    class Meta:
        ordering = ['cable', 'number']
        unique_together = ('cable', 'number')
        verbose_name = "纤芯"
        verbose_name_plural = "纤芯"

    def __str__(self):
        return f"{self.cable.name} - {self.number} ({self.get_tube_color_display()}/{self.get_fiber_color_display()})"

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('plugins:netbox_osp:fiberstrand', args=[self.pk])

    def get_tube_color_color(self):
        return FiberColorChoices.colors.get(self.tube_color)

    def get_fiber_color_color(self):
        return FiberColorChoices.colors.get(self.fiber_color)

    def get_status_color(self):
        return FiberStrandStatusChoices.colors.get(self.status)
