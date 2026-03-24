CREATE TABLE Invoices (
    Id INT IDENTITY PRIMARY KEY,
    InvoiceType NVARCHAR(10),
    InvoiceNo NVARCHAR(100),
    InvoiceDate DATE,
    CustomerName NVARCHAR(255),
    VendorName NVARCHAR(255),
    JobNo NVARCHAR(100),
    Currency NVARCHAR(10),
    Subtotal DECIMAL(18,2),
    VatAmount DECIMAL(18,2),
    WHTAmount DECIMAL(18,2),
    TotalAmount DECIMAL(18,2),
    FilePath NVARCHAR(500),
    CreatedAt DATETIME DEFAULT GETDATE()
);

CREATE TABLE InvoiceItems (
    Id INT IDENTITY PRIMARY KEY,
    InvoiceId INT,
    Description NVARCHAR(255),
    Currency NVARCHAR(10),
    Quantity DECIMAL(18,2),
    UnitRate DECIMAL(18,2),
    Amount DECIMAL(18,2),

    FOREIGN KEY (InvoiceId) REFERENCES Invoices(Id)
);