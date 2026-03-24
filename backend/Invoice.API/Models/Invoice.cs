using Newtonsoft.Json;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace Invoice.API.Models
{
    public class Invoice
    {
        public int Id { get; set; }

        [JsonProperty("invoicetype")]
        public string? InvoiceType { get; set; }

        [JsonProperty("invoiceno")]
        public string? InvoiceNo { get; set; }

        [JsonProperty("date")]
        public DateTime? InvoiceDate { get; set; }
        
        [JsonProperty("customer")]
        public string? CustomerName { get; set; }

        [JsonProperty("vendor")]
        public string? VendorName { get; set; }

        [JsonProperty("job_no")]
        public string? JobNo { get; set; }

        [JsonProperty("currency")]
        public string? Currency { get; set; }

        public decimal? Subtotal { get; set; }

        [JsonProperty("vat")]
        public decimal? VatAmount { get; set; }

        [JsonProperty("wht")]
        public decimal? WHTAmount { get; set; }

        [JsonProperty("total")]
        public decimal? TotalAmount { get; set; }

        [JsonProperty("invoiceno")]
        public string? FilePath { get; set; }

        [JsonProperty("items")]
        public List<InvoiceItem>? Items { get; set; }
    }
}
