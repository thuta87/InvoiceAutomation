using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;
using System.Net.Http.Headers;
using Newtonsoft.Json;

namespace Invoice.API.Services
{

    public class OCRService
    {
        private readonly HttpClient _httpClient;

        public OCRService(HttpClient httpClient)
        {
            _httpClient = httpClient;
        }

        public async Task<dynamic> ExtractInvoice(IFormFile file)
        {
            using var content = new MultipartFormDataContent();

            using var stream = file.OpenReadStream();

            var fileContent = new StreamContent(stream);

            fileContent.Headers.ContentType = new MediaTypeHeaderValue("application/pdf");

            content.Add(fileContent, "file", file.FileName);

            var response = await _httpClient.PostAsync(
                "http://127.0.0.1:8000/extract",
                content
            );

            if (!response.IsSuccessStatusCode)
            {
                throw new Exception($"OCR API failed: {response.StatusCode}");
            }

            var json = await response.Content.ReadAsStringAsync();

            return JsonConvert.DeserializeObject(json);
        }
    }
}
