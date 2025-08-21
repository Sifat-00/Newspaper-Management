from rest_framework.routers import DefaultRouter
from .views import ArticleView
from django.urls import path,include
from .views import RatingCreate,HomepageArticles,CategoryView,ArticleDetailView
router = DefaultRouter()

router.register(r'articles',ArticleView,basename='articles')




urlpatterns = [
    path('api-auth/',include('rest_framework.urls')),
     path('', include(router.urls)), 
    path('rate/',RatingCreate.as_view(), name='article-rate'),
     path('homepage/',HomepageArticles.as_view(), name='homepage-article'),
    path('details/<int:id>/', ArticleDetailView.as_view(), name='article-detail'),

     path('category/<str:category>', CategoryView.as_view(), name='category-article'),

]