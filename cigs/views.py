from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Cigarette
from .forms import CigaretteForm

def login_view(request):
    """登录视图"""
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, '登录成功！')
            return redirect('index')
        else:
            messages.error(request, '用户名或密码错误！')

    return render(request, 'login.html')

@login_required
def logout_view(request):
    """注销视图"""
    logout(request)
    messages.success(request, '已成功退出登录')
    return redirect('login')

@login_required
def index(request):
    """后台主页"""
    total_cigarettes = Cigarette.objects.count()
    low_stock = Cigarette.objects.filter(stock__lt=10).count()
    context = {
        'total_cigarettes': total_cigarettes,
        'low_stock': low_stock,
    }
    return render(request, 'index.html', context)

@login_required
def cigarette_list(request):
    """香烟列表（带分页和搜索）"""
    cigarettes = Cigarette.objects.all()
    search_query = request.GET.get('search', '')

    if search_query:
        cigarettes = cigarettes.filter(
            Q(name__icontains=search_query) |
            Q(brand__icontains=search_query)
        )

    # 分页，每页20条记录
    paginator = Paginator(cigarettes, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'cigarette_list.html', context)

@login_required
def cigarette_create(request):
    """创建香烟"""
    if request.method == 'POST':
        form = CigaretteForm(request.POST)
        if form.is_valid():
            cigarette = form.save(commit=False)
            cigarette.created_by = request.user
            cigarette.save()
            messages.success(request, '香烟信息添加成功！')
            return redirect('cigarette_list')
    else:
        form = CigaretteForm()

    return render(request, 'cigarette_form.html', {'form': form, 'title': '添加香烟'})

@login_required
def cigarette_update(request, pk):
    """更新香烟"""
    cigarette = get_object_or_404(Cigarette, pk=pk)

    if request.method == 'POST':
        form = CigaretteForm(request.POST, instance=cigarette)
        if form.is_valid():
            form.save()
            messages.success(request, '香烟信息更新成功！')
            return redirect('cigarette_list')
    else:
        form = CigaretteForm(instance=cigarette)

    return render(request, 'cigarette_form.html', {'form': form, 'title': '编辑香烟'})

@login_required
def cigarette_delete(request, pk):
    """删除香烟"""
    cigarette = get_object_or_404(Cigarette, pk=pk)

    if request.method == 'POST':
        cigarette.delete()
        messages.success(request, '香烟信息删除成功！')
        return redirect('cigarette_list')

    return render(request, 'cigarette_confirm_delete.html', {'cigarette': cigarette})
