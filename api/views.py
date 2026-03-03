
from api.serialized import serializedproduct
from api.models import product
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import mixins
from rest_framework import generics
from rest_framework import permissions

@api_view(["GET","POST"])

def prod(request):
   
    if request.method=="GET":
         products=product.objects.all()
         serializer=serializedproduct(products,many=True)
         return Response(serializer.data)
    
    elif request.method=="POST":
        serializer=serializedproduct(data=request.data)
        if serializer.is_valid():
             serializer.save()
             return Response(status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET","PUT","DELETE"])
def prod_detail(request,pk):

     try:
         serial=product.objects.get(pk=pk)
     except product.DoesNotExist:
          return Response(status=status.HTTP_404_NOT_FOUND)

     if request.method=="GET":
          serializer=serializedproduct(serial)
          return Response(serializer.data)
     
     elif request.method=="PUT":
          serializer=serializedproduct(serial,data=request.data,partial=True)
          if serializer.is_valid():
               serializer.save()
               return Response(serializer.data,status=status.HTTP_200_OK)
          return Response(status=status.HTTP_400_BAD_REQUEST)
     
     elif request.method=="DELETE":
          serial.delete()
          return Response(status=status.HTTP_204_NO_CONTENT)


class prod(APIView):
     permission_classes = [permissions.IsAuthenticatedOrReadOnly]
     def get(self,request):
        prod=product.objects.all()
        serial=serializedproduct(prod,many=True)
        return Response(serial.data)
          
     def post(self,request):
        serial=serializedproduct(data=request.data)
        if serial.is_valid():
            serial.save()
            return Response(status=status.HTTP_201_CREATED)
        return Response(serial.errors, status=status.HTTP_400_BAD_REQUEST)
          
class prod_detail(APIView):
     permission_classes = [permissions.IsAuthenticatedOrReadOnly]
     def get_object(self,pk):
        try:
           return product.objects.get(pk=pk)
        except product.DoesNotExist:
           return None

     def get(self,request,pk):
        serial=self.get_object(pk)
        if serial is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        serializer=serializedproduct(serial)
        return Response(serializer.data)
            
     def put(self,request,pk):
         serial=self.get_object(pk)
         if serial is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
         
         serializer=serializedproduct(serial,data=request.data,partial=True)
         if serializer.is_valid():
             serializer.save()
             return Response(serializer.data,status=status.HTTP_200_OK)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     def delete(self,request,pk):
         
         serial=self.get_object(pk)
         if serial is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
         serial.delete()
         return Response(status=status.HTTP_204_NO_CONTENT)
     

class prod(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    queryset=product.objects.all()
    serializer_class=serializedproduct

    def get(self,request,*args,**kwargs):
        return self.list(request,*args,**kwargs)
    
    def post(self,request,*args,**kwargs):
        return self.create(request,*args,**kwargs)
    

class prod_detail(  mixins.RetrieveModelMixin, mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView,):
     permission_classes = [permissions.IsAuthenticatedOrReadOnly]

     queryset=product.objects.all()
     serializer_class=serializedproduct
     
     def get(self,request,*args,**kwargs):
         return self.retrieve(request,*args,**kwargs)
     
     def put(self,request,*args,**kwargs):
         return self.partial_update(request,*args,**kwargs)
     
     def delete(self,request,*args,**kwargs):
         return self.destroy(request,*args,**kwargs)
         

class prod(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    queryset=product.objects.all()
    serializer_class=serializedproduct

class prod_detail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    queryset=product.objects.all()
    serializer_class=serializedproduct
