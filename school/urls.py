import debug_toolbar
from django.urls import path, include

from .views import StudentsView

urlpatterns = [
    path('', StudentsView.as_view(), name='students'),
    path('__debug__/', include(debug_toolbar.urls)),
]