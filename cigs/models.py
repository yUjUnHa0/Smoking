from django.db import models
from django.contrib.auth.models import User

class Cigarette(models.Model):
    """香烟信息模型"""
    # 规格选择（基于用户确认的标准格式）
    SPECIFICATION_CHOICES = [
        ('20支/包', '20支/包'),
        ('10支/包', '10支/包'),
        ('硬盒', '硬盒'),
        ('软盒', '软盒'),
        ('其他', '其他'),
    ]

    name = models.CharField('香烟名称', max_length=100)
    brand = models.CharField('品牌', max_length=50)
    purchase_price = models.DecimalField('进价', max_digits=10, decimal_places=2)
    sale_price = models.DecimalField('售价', max_digits=10, decimal_places=2)
    stock = models.IntegerField('库存', default=0)
    specification = models.CharField('规格', max_length=20, choices=SPECIFICATION_CHOICES, default='20支/包')
    notes = models.TextField('备注', blank=True, null=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='创建人')

    class Meta:
        verbose_name = '香烟'
        verbose_name_plural = '香烟管理'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand} - {self.name}"

    def profit_margin(self):
        """计算利润率"""
        if self.purchase_price > 0:
            return ((self.sale_price - self.purchase_price) / self.purchase_price) * 100
        return 0
