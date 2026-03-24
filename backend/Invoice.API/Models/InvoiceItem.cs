using Newtonsoft.Json;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace Invoice.API.Models
{
    public class InvoiceItem
    {
        public int Id { get; set; }

        public int InvoiceId { get; set; }

        [JsonProperty("description")]
        public string? Description { get; set; }

        [JsonProperty("currency")]
        public string? Currency { get; set; }

        [JsonProperty("quantity")]
        public decimal? Quantity { get; set; }

        [JsonProperty("unit_rate")]
        public decimal? UnitRate { get; set; }

        [JsonProperty("amount")]
        public decimal? Amount { get; set; }
    }
}
