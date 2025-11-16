import io

from rest_framework import serializers
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer

from .models import Data


# class WomenModel:
#     def __init__(self, title, content):
#         self.title = title
#         self.content = content


class DataSerializer(serializers.ModelSerializer):
    class Meta:
        model = Data
        fields = "__all__"




