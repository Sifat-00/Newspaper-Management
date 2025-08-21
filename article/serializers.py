from .models import Rating

from .models import Article
from rest_framework import serializers

class ArticleSerializer(serializers.ModelSerializer):


    
    author = serializers.StringRelatedField(read_only=True)

    average_rating = serializers.FloatField(read_only=True)

    class Meta:
        model = Article
        fields = ['id','headline', 'body', 'category','publishing_time','author','average_rating']



class RatingSerializer(serializers.ModelSerializer):


    user = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Rating

        fields = ['user','article','value','id','created_at']

    def create(self,valid_data):


        valid_data['user'] = self.context['request'].user

        return super().create(valid_data)
    


class HomeArcticlesSerializer(serializers.ModelSerializer):


    body = serializers.SerializerMethodField()
    
    class Meta:

        model = Article

        fields = ['headline','body']

    def get_body(self,obj):

        return obj.body[:50]
    
class CategorySerializer(serializers.ModelSerializer):

    average_rating = serializers.FloatField(read_only=True)

    
    body = serializers.SerializerMethodField()
    
    class Meta:

        model = Article


        fields = ['headline', 'body', 'average_rating']

    def get_body(self, obj):


        return obj.body[:150]




class DetailSerializer(serializers.ModelSerializer):

    article_related = serializers.SerializerMethodField()
    
    class Meta:
        model = Article

        fields = ['headline', 'body', 'article_related']

    def get_article_related(self, obj):

        related = Article.objects.filter( category=obj.category).exclude(id= obj.id)[:2]

        return [{'headline': a.headline} for a in related]
