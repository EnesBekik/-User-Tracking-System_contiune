from django.db import models


#todo  Burada aslında bir model tanımlamış olduk django da her model bir sınıf olarak tanımlanır 
class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True) #todo Burada uniqe=true yaparak bu email ile sadece 1 hesap oluşturulmasına izin verildi başak bir hesap açılamaz bu email ile 
    username=models.CharField(max_length=100)
    
    
    #TODO  Bu def bloğu sayesinde nesneyi döndürünce yazdırmış oluruz ve yazdırılan şeyin görünmesini sağlar (admin paneli veya konsol için)
    def __str__(self):
        return self.name
    
class Posts(models.Model):
    #TODO bir alttaki blok ile  gönderi hangi kullanıcıya ait onu belirleriz / on_delete ise eğer kullanıcı silinirse gönderileri de siler  / related_name ise admin panelinde kullanıcıya ait olan post'ları gösterir ve ilişkileri kurmamızı sağlar 
    user=models.ForeignKey(User, on_delete=models.CASCADE , related_name='posts')
    title=models.CharField(max_length=200)
    body=models.TextField()
    
    def __str__(self):
        return self.title
    #todo yine aynı şekil dönen veriyi yazdırmamızı sağlar ekrana veya consola

class Comment(models.Model): #todo bir posta yapılmış yorumdur
    post=models.ForeignKey(Posts, on_delete=models.CASCADE, related_name='comments')
   #todo burada post ile comment iliskisi kuruldu yani yorumun hangi posta bağlı olduğu ilişkisi var  anlayacağın bu related_name  sayesinde filan ilişkiler kuruluyor
    name=models.CharField(max_length=100)
    email=models.EmailField()
    body=models.TextField()
    
    def __str__(self):
        return f"Comment by {self.name}"
    

class Album(models.Model): #todo kullanıcının oluşturduğu albümdür 
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='albums')
    #todo yine  aynı şekil ilşki kurar ve bu albüm hangi kullanıcıya ait onu anlarız 
    title=models.CharField(max_length=200)
    
    def __str__(self):
        return self.title
    
class Photo(models.Model):#todo bir albümde yer alan fotoğraf 
    album=models.ForeignKey(Album, on_delete=models.CASCADE ,related_name='photos')
    #todo fotoğrafın bağlı olduğu albümü anlarız
    title=models.CharField(max_length=200)
    url=models.URLField()
    thumbnail_url=models.URLField()
    #todo  fotoğrafın adı , tam URL'si ve küçük halini (thumbnail) anlarız
    
    def __str__(self):
        return self.title
    
class Todo(models.Model):#todo kullanıcının yapılacak işi anlarız
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='todos')
    title=models.CharField(max_length=200)
    completed=models.BooleanField(default=False)
    #todo Görev tamamlandı mı? Varsayılan olarak tanımlanmamış çünkü false olarak verilmiş 
    
    def __str__(self):
        return self.title