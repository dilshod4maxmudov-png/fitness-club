import time


def timing_middleware(get_response):
    def middleware(request):
        start = time.time()

        response = get_response(request)

        end = time.time()

        print(f"{request.path} - {end - start:.4f} soniya")

        return response

    return middleware