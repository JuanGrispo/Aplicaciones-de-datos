from django.db import models
from django.contrib.auth.models import User

class GraphConf(models.Model):
    user=models.ForeignKey('auth.User', on_delete=models.CASCADE)

    name=models.CharField(max_length=100,null=True, blank=True) #Name associated with the configuration
    description=models.TextField(blank=True,null=True) #Description of the configuration

    #Function fields
    formula = models.CharField(max_length=100)
    xinf=models.FloatField(default=-1.0)
    xsup=models.FloatField(default=1.0)
    yinf=models.FloatField(default=-1.0)
    ysup=models.FloatField(default=1.0)

    #Functional important fields
    max_fx=models.JSONField(default=list)
    min_fx=models.JSONField(default=list)
    roots=models.JSONField(default=list)

    #Limit fields
    xlim=models.CharField(max_length=5, default='0',null=True, blank=True)
    limit=models.FloatField(null=True, blank=True,default=0.0)

    #Derivative and integral fields
    diff_f=models.CharField(max_length=100)
    int_f=models.CharField(max_length=100)

    #Numerical methods fields
    module_fft=models.JSONField(default=list)
    x_numeric_root=models.FloatField(null=True, blank=True,default=0.0)
    numeric_root=models.FloatField(default=0.0,null=True, blank=True)
    xinf_integrate=models.FloatField(default=-1.0,null=True, blank=True)
    xsup_integrate=models.FloatField(default=1.0,null=True, blank=True)
    num_integrate=models.FloatField(default=0.0,null=True, blank=True)
    interpolation_lagr=models.JSONField(default=list)

    #Graph image fields
    graph_image=models.ImageField(upload_to='graph_images/', null=True, blank=True)
    graph_image_aux=models.ImageField(upload_to='graph_images/', null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at'] 
        verbose_name = "Graph Configuration"