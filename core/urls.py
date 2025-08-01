
#todo core/urls.py  dosyasını oluşturup bu viewset'leri routura eklemek 
#todo yani endpointleri  "/api/users/" , "/api/posts/" gibi yollarla frontend'e açacağız 
#todo bu urls.py dosaysı şu işe yarar o da şu ki :
#todo  ben viewset  yazdım ama bunu URL üzerinden erişilebilir hale getirmek için bir router'a bağlamam lazım 

#todo Router, senin ModelViewSet’lerini otomatik olarak alır ve onların CRUD işlemleri için URL path'lerini üretir.
#todo Yani sen /users/, /users/5/, /users/5/delete/ gibi URL'leri elle yazmak zorunda kalmazsın, router bunu senin yerine otomatik yapar.

from rest_framework.routers import DefaultRouter 
#todo Django rest framework'ün router sstemini çağırıyoruz 
#todo router  , viewset'lerden otomatik URL yapıları oluşturur 
from .views import UserViewSet,PostViewSet,CommentViewSet,AlbumViewSet,PhotoViewSet,TodoViewSet
#todo daha önce views.py içinde yazdığımız viewsetleri bu dosyada kullanmak için cağırıyoruz


router=DefaultRouter()
#todo router nesnesini oluşturduk

router.register(r'users',UserViewSet) #todo artık /users/ , /users/1 gibi endpointler otomatik olarak oluşturulacak
router.register(r'posts',PostViewSet)
router.register(r'comments',CommentViewSet)
router.register(r'albums',AlbumViewSet)
router.register(r'photos',PhotoViewSet)
router.register(r'todos',TodoViewSet)

urlpatterns = router.urls
#todo router'ın oluşturduğu tüm URL'leri  Djangoya tanıtıyoruz 