import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Book


def json_response(data, status=200):
    return JsonResponse(data, status=status, json_dumps_params={'ensure_ascii': False})


# ─── GET semua buku / POST buku baru ───────────────────────────────────────────
@csrf_exempt
@require_http_methods(["GET", "POST"])
def book_list(request):

    # GET /api/books/ — ambil semua data buku
    if request.method == "GET":
        books = Book.objects.all().order_by('id')
        return json_response({
            "status":  "success",
            "message": "Data buku berhasil diambil",
            "total":   books.count(),
            "data":    [b.to_dict() for b in books],
        })

    # POST /api/books/ — tambah buku baru
    if request.method == "POST":
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return json_response({"status": "error", "message": "Body JSON tidak valid"}, 400)

        judul     = body.get("judul", "").strip()
        pengarang = body.get("pengarang", "").strip()
        tahun     = body.get("tahun")
        stok      = body.get("stok", 0)

        if not judul or not pengarang or tahun is None:
            return json_response({
                "status":  "error",
                "message": "Field 'judul', 'pengarang', dan 'tahun' wajib diisi",
            }, 400)

        book = Book.objects.create(judul=judul, pengarang=pengarang, tahun=tahun, stok=stok)
        return json_response({
            "status":  "success",
            "message": "Buku berhasil ditambahkan",
            "data":    book.to_dict(),
        }, 201)


# ─── GET / PUT / DELETE buku berdasarkan ID ────────────────────────────────────
@csrf_exempt
@require_http_methods(["GET", "PUT", "DELETE"])
def book_detail(request, book_id):

    try:
        book = Book.objects.get(pk=book_id)
    except Book.DoesNotExist:
        return json_response({"status": "error", "message": f"Buku dengan ID {book_id} tidak ditemukan"}, 404)

    # GET /api/books/<id>/ — detail satu buku
    if request.method == "GET":
        return json_response({
            "status":  "success",
            "message": f"Data buku ID {book_id} berhasil diambil",
            "data":    book.to_dict(),
        })

    # PUT /api/books/<id>/ — update buku
    if request.method == "PUT":
        try:
            body = json.loads(request.body)
        except json.JSONDecodeError:
            return json_response({"status": "error", "message": "Body JSON tidak valid"}, 400)

        book.judul     = body.get("judul",     book.judul)
        book.pengarang = body.get("pengarang", book.pengarang)
        book.tahun     = body.get("tahun",     book.tahun)
        book.stok      = body.get("stok",      book.stok)
        book.save()

        return json_response({
            "status":  "success",
            "message": f"Buku ID {book_id} berhasil diperbarui",
            "data":    book.to_dict(),
        })

    # DELETE /api/books/<id>/ — hapus buku
    if request.method == "DELETE":
        book.delete()
        return json_response({
            "status":  "success",
            "message": f"Buku ID {book_id} berhasil dihapus",
            "data":    None,
        })
