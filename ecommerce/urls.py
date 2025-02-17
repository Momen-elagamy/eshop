# urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),

    # API Endpoints
    path('api/v1/currencies/', include('currencies.urls')),
    path('api/v1/shipping_methods/', include('shipping_methods.urls')),
    path('api/v1/returns/', include('returns.urls')),
    path('api/v1/ratings/', include('ratings.urls')),
    path('api/v1/ads/', include('ads.urls')),
    path('api/v1/analytics/', include('analytics.urls')),
    path('api/v1/reviews/', include('reviews.urls')),
    path('api/v1/faqs/', include('faqs.urls')),
    path('api/v1/support_tickets/', include('support_tickets.urls')),
    path('api/v1/blog/', include('blog.urls')),
    path('api/v1/notifications/', include('notifications.urls')),
    path('api/v1/recommendation/', include('recommendation.urls')),
    path('api/v1/membership/', include('membership.urls')),
    path('api/v1/loyalty/', include('loyalty.urls')),
    path('api/v1/reports/', include('reports.urls')),
    path('api/v1/settings/', include('settings.urls')),
    path('api/v1/product/', include('product.urls')),
    path('api/v1/category/', include('category.urls')),
    path('api/v1/cart/', include('cart.urls')),
    path('api/v1/checkout/', include('checkout.urls')),
    path('api/v1/order/', include('order.urls')),
    path('api/v1/dashboard/', include('dashboard.urls')),

    # Authentication
    path('accounts/', include('allauth.urls')),
    path('api/auth/', include('dj_rest_auth.urls')),
    path('api/auth/registration/', include('dj_rest_auth.registration.urls')),
    path('api/auth/', include('auth.urls')),  # تغيير اسم التطبيق لتجنب التعارض

    # Documentation
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)