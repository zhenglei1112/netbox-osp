from netbox.choices import ChoiceSet

class FiberColorChoices(ChoiceSet):
    # TIA-598-A 标准 12 色
    CHOICES = [
        ('blue', 'Blue (蓝)', 'blue'),
        ('orange', 'Orange (橙)', 'orange'),
        ('green', 'Green (绿)', 'green'),
        ('brown', 'Brown (棕)', 'brown'),
        ('slate', 'Slate (灰)', 'gray'),
        ('white', 'White (白)', 'white'),
        ('red', 'Red (红)', 'red'),
        ('black', 'Black (黑)', 'black'),
        ('yellow', 'Yellow (黄)', 'yellow'),
        ('violet', 'Violet (紫)', 'purple'),
        ('rose', 'Rose (粉)', 'pink'),
        ('aqua', 'Aqua (青)', 'cyan'),
    ]

class FiberStrandStatusChoices(ChoiceSet):
    CHOICES = [
        ('available', '空闲', 'green'),
        ('spliced', '已熔接', 'blue'),
        ('terminated', '已成端', 'cyan'),
        ('bad', '坏芯', 'red'),
    ]
