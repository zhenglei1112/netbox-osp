from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import OSPCable, FiberStrand
from .constants import FiberColorChoices

@receiver(post_save, sender=OSPCable)
def generate_fiber_strands(sender, instance, created, **kwargs):
    if created:
        strands_to_create = []
        for i in range(instance.fiber_count):
            index = i 
            
            # TIA-598 color logic
            tube_index = (index // 12) % 12 
            fiber_index = index % 12
            
            tube_color = FiberColorChoices.CHOICES[tube_index][0]
            fiber_color = FiberColorChoices.CHOICES[fiber_index][0]
            
            strands_to_create.append(
                FiberStrand(
                    cable=instance,
                    number=i + 1,
                    tube_color=tube_color,
                    fiber_color=fiber_color
                )
            )
        
        FiberStrand.objects.bulk_create(strands_to_create)
