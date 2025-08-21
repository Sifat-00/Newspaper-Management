from rest_framework import viewsets
from rest_framework.response import Response

from .serializers import CategorySerializer
from rest_framework.permissions import BasePermission
from rest_framework.permissions import IsAuthenticated
from .models import Article
from rest_framework import generics, permissions
from .models import Rating
from .serializers import RatingSerializer,ArticleSerializer,HomeArcticlesSerializer,DetailSerializer

class Edit(BasePermission):


    def has_permission(self,request,view):

        return request.user.is_authenticated and request.user.role =='editor'


class ArticleView(viewsets.ModelViewSet):


    queryset = Article.objects.all().order_by('-publishing_time')

    serializer_class = ArticleSerializer

    def get_permissions(self):

        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [Edit]


        else:
            permission_classes = [IsAuthenticated] 

        return [permission() for permission in permission_classes]
    


    def create(self, request,*args,**kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save(author=request.user)

        return Response(serializer.data, status=201)




class RatingCreate(generics.CreateAPIView):

    

    permission_classes = [permissions.IsAuthenticated] 

    serializer_class = RatingSerializer

    def  perform_create(self,serializer):

        serializer.save(user= self.request.user)

        
class HomepageArticles(generics.ListAPIView):

    queryset = Article.objects.all().order_by('-publishing_time')

    serializer_class = HomeArcticlesSerializer


class CategoryView(generics.ListAPIView):


    serializer_class = CategorySerializer

    def get_queryset(self):

        category = self.kwargs['category']

        return Article.objects.filter(category=category).order_by( '-rating_count','-rating_total')
    

class ArticleDetailView(generics.RetrieveAPIView):

    queryset = Article.objects.all()

    serializer_class = DetailSerializer

    lookup_field = 'id'