from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Medicine
from .forms import MedicineForm

class ListView(View):
    def get(self,request):
        dorilar = Medicine.objects.all()
        return render(request, 'index.html', {'dorilar': dorilar})



class CreateMedicene(View):
    def get(self, request):
        form  = MedicineForm()
        return render(request, 'create_medice.html', {'form': form})

    def post(self,request):
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
        return render(request, 'create_medice.html', {'form': form})

    # def post(self, request):
    #     form = MedicineForm(request.POST)
    #     if form.is_valid():
    #         dori = Medicine.objects.create(
    #             title = form.cleaned_data['title'],
    #             price = form.cleaned_data['price'],
    #             # image = form.cleaned_data['image'],
    #             created_at = form.cleaned_data['created_at'],
    #             expire_date = form.cleaned_data['expire_date'],
    #             desc=form.cleaned_data['desc']
    #         )
    #         return redirect('index')
    #     else:
    #         return render(request, 'create_medice.html', {'form': form})



class DeleteMedicine(View):
    def get(self,request, id):
        medicine = get_object_or_404(Medicine, pk=id)
        medicine.delete()
        return redirect('index')

class DetailMedicine(View):
    def get(self,request, pk):
        dori = Medicine.objects.filter(pk=pk).first()
        print(4444, dori)
        return render(request, 'detail.html', {'dori': dori})

class UpdateView(View):
    def get(self,request, pk):
        dori = Medicine.objects.get(id=pk)
        form = MedicineForm(instance=dori)
        return render(request, 'update_medice.html', {'form': form})

    def post(self,request, pk):
        dori = Medicine.objects.get(id=pk)
        form = MedicineForm(request.POST, instance=dori)
        if form.is_valid():
            form.save()
            return redirect('detail', dori.pk)
        return render(request, 'update_medice.html', {'form': form})
















#
# class ListView(View):
#     def get(self,  request):
#         medicines = Medicine.objects.all()
#         return render(request, 'index.html', {'medicines': medicines})
#
#
# class DetailView(View):
#     def get(self, request, pk):
#         dori = get_object_or_404(Medicine, id=pk)
#         return render(request, 'detail.html', {'dori': dori})
#
#
# class CreateView(View):
#     def get(self, request):
#         return render(request, 'create_medice.html')
#
#     def post(self, request):
#         print(request.POST)
#         title = request.POST.get('title')
#         price = request.POST.get('price')
#         created_at = request.POST.get('created_at')
#         experi_date = request.POST.get('experi_date')
#         desc = request.POST.get('desc')
#
#         dori = Medicine.objects.create(
#             title = title,
#             price = price,
#             created_at = created_at,
#             experi_date = experi_date,
#             desc = desc,
#         )
#         dori.save()
#         return redirect('index')
#
# class UpdateView(View):
#     def get(self, request, pk):
#         dori = Medicine.objects.filter(id=pk).first()
#         return render(request, 'update_medice.html', {'dori': dori})
#
#     def post(self, request, pk):
#         dori = Medicine.objects.filter(id=pk).first()
#         dori.title = request.POST.get('title')
#         dori.price = request.POST.get('price')
#         dori.created_at = request.POST.get('created_at')
#         dori.experi_date = request.POST.get('experi_date')
#         dori.desc = request.POST.get('desc')
#
#         dori.save()
#         return redirect('index')
#
#
# class DeleteView(View):
#     def get(self, request, pk):
#         dori = Medicine.objects.filter(id=pk).first()
#         dori.delete()
#         return redirect('index')
#
#





































# def index(request):
#     data = Medicine.objects.all()
#
#     conext = {
#         'dorilar' : data,
#     }
#     return render(request, 'index.html', conext)
# def detail(request, medice_id):
#     dori = Medicine.objects.get(id=medice_id)
#     print(dori)
#     return render(request, 'detail.html', {'dori': dori})
#
# def create_medicne(request):
#     if request.method == 'POST':
#         title = request.POST['title']
#         price = request.POST['price']
#         created_at = request.POST['created_at']
#         experi_date = request.POST['experi_date']
#         desc = request.POST['desc']
#
#         dori = Medicine.objects.create(
#             title = title,
#             price = price,
#             created_at = created_at,
#             experi_date =  experi_date,
#             desc = desc
#         )
#         dori.save()
#         return redirect('index')
#     return render(request, 'create_medice.html')
#
#
# def update(request, id):
#     dori = Medicine.objects.get(id=id)
#
#     if request.method == "POST":
#         dori.title = request.POST['title']
#         dori.price = request.POST['price']
#         dori.created_at = request.POST['created_at']
#         dori.experi_date = request.POST['experi_date']
#         dori.desc = request.POST['desc']
#         dori.save()
#         return redirect('index')
#     return render(request, 'update_medice.html', {'dori': dori})
#
#
#
# def delete(request, id):
#     dori = Medicine.objects.get(id=id)
#     dori.delete()
#     return redirect('index')
#
