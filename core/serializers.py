from rest_framework import serializers
#todo bu framework ile django rest framework'ün serializers modülünü içeriye kaydettik aktarıyoruz / Bununla modelleri JSON formatına çeviriyoruz (veya tersine de aynı şekilde ) 


from .models import User,Posts,Comment,Album,Photo,Todo
#todo  daha önce models.py içinde yazdığımız modelleri bu dosya da kullanmak için çağırıyoruz 



class UserSerializer(serializers.ModelSerializer): #todo User modelini temsil edecek bir serializer tanımladık 
    #todo bu sınıf ModelSerializerdan türemiştir .Böylece modelle birebir çalışır 
    class Meta:
        model = User #todo bunun  sayesinde Bu serializer hangi modele ait olduğunu anlarız 
        fields = '__all__'  #todo Tüm alanları dahil et (id,name,email,username...)
        
        
        
#todo Tüm diğer modeller (post,comment,album,photo,todo) için de aynı mantıkla serializer yapıyoruz 
#todo yani  hepsi ModelSerializer kullanılıyor ve fields='__all__' diyerek modeldeki tüm alanları JSON formatına çeviriyoruz
#todo bu serializer sınıflarını ,viewSet'lerde API  endpointlerine kulllanacağız 
#todo ÖRNEĞİN serializer = PostSerializer(post_instance) bu şekil bir kod bize verileri json formatına çevirip verecek ve 
#todo bu eşkil bir formatta karşımıza gelecek 
# {
#   "id": 5,
#   "user": 2,
#   "title": "Post Başlığı",
#   "body": "İçerik burada..."
# }


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model=Posts
        fields='__all__'
        

class Commentserializer(serializers.ModelSerializer):
    class Meta:
        model=Comment
        fields='__all__'
        
        
class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model=Album
        fields='__all__'
        
        
class PhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Photo
        fields='__all__'
        
        
class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model=Todo
        fields='__all__'