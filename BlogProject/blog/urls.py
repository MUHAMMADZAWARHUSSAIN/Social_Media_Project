from django.urls import path
from .views import (
    UserRegistrationView,
    UserLoginView,
    ListDataView,
    PostData,
    LikeView,
    ProfileUser
)

urlpatterns = [
    
    path('register/', UserRegistrationView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('', ListDataView.as_view(), name='list-data'),
    path('post-form/', PostData.as_view(), name='post-form'),
    path('like-post/<int:post_id>/', LikeView.as_view(), name='like-post'),
    path('profile/<str:username>/', ProfileUser.as_view(), name='profile'),

]


