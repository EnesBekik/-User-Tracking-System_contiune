from rest_framework import viewsets
#todo django rest framework'un Modelviewset özelliğini kullanmak için viewset modülünü çağırıyoruz 
#todo bu modül şu işe yarıyor ki CRUD işlemlerini otomatik olarak yapacak yani create,read,update,delete gibi islemleri otomatik olarak yapacak

from .models import User,Posts,Comment,Album,Photo,Todo
from .serializers import UserSerializer,PostSerializer,Commentserializer,AlbumSerializer,PhotoSerializer,TodoSerializer
#todo burda ise kullancağımız modelleri ve serializerleri cağırıyoruz



class UserViewSet(viewsets.ModelViewSet):
    #todo Modelviewset: CRUD işlemlerini otomatik olarak halleder (GET ,POST,PUT,DELETE)
    queryset=User.objects.all() #todo bu viewset hangi veriler  üzerinde çalışacak onları belirler / Mesela burada bütün veriler üzerinde çalışacak 
    serializer_class=UserSerializer #todo  hangi serializeri kullanacak onu belirler
    
    
class PostViewSet(viewsets.ModelViewSet):
    queryset=Posts.objects.all()
    serializer_class=PostSerializer
    

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class=Commentserializer
    
    
class AlbumViewSet(viewsets.ModelViewSet):
    queryset=Album.objects.all()
    serializer_class=AlbumSerializer
    
    
class PhotoViewSet(viewsets.ModelViewSet):
    queryset=Photo.objects.all()
    serializer_class=PhotoSerializer
    
    
class TodoViewSet(viewsets.ModelViewSet):
    queryset=Todo.objects.all()
    serializer_class=TodoSerializer    
    
    
    
#todo Bu ViewSet’ler sayesinde şu otomatik URL’ler oluşur:

#todo HTTP Yöntemi	URL	Açıklama
#todo GET	/posts/	Tüm postları getir
#todo GET	/posts/1/	ID=1 olan postu getir
#todo POST	/posts/	Yeni post oluştur
#todo PUT/PATCH	/posts/1/	Güncelle
#todo DELETE	/posts/1/	Sil

