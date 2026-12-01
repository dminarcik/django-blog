from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from blog.forms import CommentForm, PostModelForm, VisitDetailModelForm, VisitModelForm
from blog.models import Comment, Post, Visit
from django.http import HttpResponseRedirect
from django.db.models import Count
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView


class CreatePost(CreateView):
    model = Post
    form_class = PostModelForm
    template_name = "blog/post.html"
    success_url = reverse_lazy("blog_index")

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.save()
        print(obj)
        return super().form_valid(form)

def blog_index(request):
    posts = Post.objects.all().order_by("-created_on")
    visits = Visit.objects.all().order_by("-visit_date")

    ## This code is to get the number of comments per post
    ## Start
    grouped_comments = (
        Comment.objects
        .values('post_id')  # The field to group by
        .annotate(
            total_comments=Count('post_id')
        )
        .order_by('-post_id')
    )

    comments = {}
    for item in grouped_comments:
        comments[item["post_id"]] = item["total_comments"]
    
    for post in posts:
        if not comments.get(post.id, None):
            comments[post.id] = 0
    ## Finish

    toronto_tz = ZoneInfo("America/Toronto")
    today = datetime.now(toronto_tz)

    if request.method == "POST":
        tmp_date = request.POST.get("week_start", None)

        if tmp_date:
            week_date = datetime.strptime(tmp_date, "%m %d %Y")

            if "submit_last" in request.POST:
                today = week_date + timedelta(days=-7)
            elif "submit_next" in request.POST:
                today = week_date + timedelta(days=7)

    visits_html = ""
    colors = ["FF7F27", "3282F6", "50B531", "F08784", "FF7F27", "3282F6", "50B531", "F08784", "FF7F27", "3282F6", "50B531", "F08784"]
    for i in range(7):
        day = today + timedelta(days=i)
        visits_html += "<div><b><u>" + day.strftime("%A - %B %d, %Y") + "</u></b></div>\n"
        visit_day = visits.filter(visit_date=day.date())

        if visit_day:
            visits_html += "<table>\n"
            for visit in visit_day:
                visits_html += f"<tr><td style='padding-left:1em;color:#FF7F27'>{visit.visitor}</td></tr>\n"

            visits_html += "</table>\n"
        else:
            visits_html += "<div style='padding-left:1em'>No visitors currently scheduled.</div>\n"

    context = {"posts": posts, "visits_html": visits_html, "week_start": today.strftime("%m %d %Y"), "comments": comments}
    return render(request, "blog/index.html", context)


def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)
    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post,
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)
    comments = Comment.objects.filter(post=post)
    context = {"post": post, "comments": comments, "form": form}

    return render(request, "blog/detail.html", context)


def blog_visit(request):
    entries = Visit.objects.all().order_by("-visit_date")
    visit_form = VisitModelForm(request.GET)
    detail_form = VisitDetailModelForm(request.POST)
        
    if request.method == "GET":
        if visit_form.is_valid():
            chosen_date = visit_form.cleaned_data['visit_date']

            entries = entries.filter(visit_date=chosen_date)
            return render(request, "blog/visit.html", {"visit_form": visit_form, "detail_form": detail_form, "entries": entries})
        else:
            toronto_tz = ZoneInfo("America/Toronto")
            today = datetime.now(toronto_tz)
            visit_form = VisitModelForm(initial={'visit_date': today})

            entries = entries.filter(visit_date=today)
            return render(request, "blog/visit.html", {"visit_form": visit_form, "detail_form": detail_form, "entries": entries})
    else:
        if detail_form.is_valid():
            chosen_date = request.GET.get('visit_date', None)
            visitor = detail_form.cleaned_data['visitor']
            # time_start = detail_form.cleaned_data['time_start']
            # time_end = detail_form.cleaned_data['time_end']

            # if chosen_date and visitor and time_start and time_end:
            if chosen_date and visitor:
                visit = Visit(
                    visitor=visitor,
                    time_start="8:00 AM",
                    time_end="9:30 PM",
                    visit_date=chosen_date
                )
                visit.save()

            entries = entries.filter(visit_date=chosen_date)

            detail_form = VisitDetailModelForm()

            visit_form = VisitModelForm(initial={'visit_date': chosen_date})

            return render(request, "blog/visit.html", {"visit_form": visit_form, "detail_form": detail_form, "entries": entries})

    return render(request, "blog/visit.html", {"visit_form": visit_form, "detail_form": detail_form, "entries": entries})
