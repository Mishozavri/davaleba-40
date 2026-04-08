
from rest_framework.throttling import ScopedRateThrottle

class PostListView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'post_list'

    def get(self, request):
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data)


class PostCreateView(APIView):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'post_create'

    def post(self, request):
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    

from .throttles import OnePostPerTenSecondsThrottle

class PostCreateView(APIView):
    throttle_classes = [ScopedRateThrottle, OnePostPerTenSecondsThrottle]
    throttle_scope = 'post_create'

    def post(self, request):
        ...