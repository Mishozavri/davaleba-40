from rest_framework.throttling import SimpleRateThrottle

class OnePostPerTenSecondsThrottle(SimpleRateThrottle):
    scope = 'post_limit'

    def get_cache_key(self, request, view):
        if request.method != 'POST':
            return None
        return self.get_ident(request)
    

from rest_framework.throttling import UserRateThrottle

class CustomUserThrottle(UserRateThrottle):
    def wait(self):
        return super().wait()

    def throttle_failure(self):
        raise Exception("Too many requests! Please slow down.")