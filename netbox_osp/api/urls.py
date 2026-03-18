from netbox.api.routers import NetBoxRouter
from . import views

router = NetBoxRouter()
router.register('osp-cables', views.OSPCableViewSet)
router.register('fiber-strands', views.FiberStrandViewSet)

urlpatterns = router.urls
