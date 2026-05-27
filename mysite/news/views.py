from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import News, Comment
from .forms import CommentForm

def news_list(request):
    query = request.GET.get('q')
    sort_by = request.GET.get('sort', '-publication_date')

    news_list = News.objects.all()

    # Поиск
    if query:
        news_list = news_list.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    # Сортировка
    news_list = news_list.order_by(sort_by)

    return render(request, 'news/news_list.html', {
        'news_list': news_list,
        'query': query,
        'sort_by': sort_by
    })

def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    comments = news.comments.all()
    comment_form = None

    if request.user.is_authenticated:
        if request.method == 'POST':
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.news = news
                comment.user = request.user
                comment.save()
                comment_form = CommentForm()  # Очищаем форму после сохранения
        else:
            comment_form = CommentForm()

    return render(request, 'news/news_detail.html', {
        'news': news,
        'comments': comments,
        'comment_form': comment_form
    })
