using Invoice.API.Data;
using Invoice.API.Services;
using Invoice.API.Models;
using Microsoft.AspNetCore.Mvc;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace Invoice.API.Controllers
{
    [ApiController]
    [Route("api/invoice")]
    public class InvoiceController : ControllerBase
    {
        private readonly OCRService _ocrService;
        private readonly AppDbContext _db;

        public InvoiceController(OCRService ocrService, AppDbContext db)
        {
            _ocrService = ocrService;
            _db = db;
        }

        [HttpPost("upload")]
        public async Task<IActionResult> Upload(IFormFile file)
        {
            var result = await _ocrService.ExtractInvoice(file);

            var invoiceJson = result.invoice;

            var invoice = new Invoice.API.Models.Invoice
            {
                InvoiceType = invoiceJson.invoice_type,
                InvoiceNo = invoiceJson.invoice_no,
                JobNo = invoiceJson.job_no,
                TotalAmount = invoiceJson.total
            };

            _db.Invoices.Add(invoice);

            await _db.SaveChangesAsync();

            return Ok(invoice);
        }
    }
}
