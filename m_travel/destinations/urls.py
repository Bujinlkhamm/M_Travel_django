from django.urls import path
from .views import post_review
from .views import (
    DestinationListView, 
    DestinationDetailView, 
    DestinationCreateView, 
    DestinationUpdateView, 
    DestinationDeleteView
)

urlpatterns = [
    path('', DestinationListView.as_view(), name='destination_list'),
    path('<int:pk>/', DestinationDetailView.as_view(), name='destination_detail'),
    path('create/', DestinationCreateView.as_view(), name='destination_create'),
    path('<int:pk>/edit/', DestinationUpdateView.as_view(), name='destination_edit'),
    path('<int:pk>/delete/', DestinationDeleteView.as_view(), name='destination_delete'),
    path('<int:destination_id>/review/', post_review, name='post_review'),
]