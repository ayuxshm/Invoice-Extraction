function uploadFile() {
    let fileInput = document.getElementById("invoiceFile").files[0];
    if (!fileInput) {
        alert("Please select a file first.");
        return;
    }

    let formData = new FormData();
    formData.append("file", fileInput);

    fetch("/upload", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert("Error: " + data.error);
        } else {
            let invoiceData = data.data.invHeaderArr[0];  

            if (!invoiceData) {
                alert("Error: No invoice details found.");
                return;
            }

            // Fill the form fields
            document.getElementById("invNumber").value = invoiceData.invNumber || "N/A";
            document.getElementById("poNumber").value = invoiceData.poNumber || "N/A";
            document.getElementById("supplierName").value = invoiceData.supplierName || "N/A";
            document.getElementById("amount").value = invoiceData.amount || "N/A";
            document.getElementById("discount").value = invoiceData.discount || "N/A";
            document.getElementById("taxAmount").value = invoiceData.taxAmount || "N/A";
            document.getElementById("vat").value = invoiceData.vat || "N/A";
            document.getElementById("sgst").value = invoiceData.sgst || "N/A";
            document.getElementById("cgst").value = invoiceData.cgst || "N/A";
            document.getElementById("igst").value = invoiceData.igst || "N/A";
            document.getElementById("invAmount").value = invoiceData.invAmount || "N/A";

            // Read the extracted details aloud
            readInvoiceDetails();
        }
    })
    .catch(error => console.error("Error:", error));
}

function readInvoiceDetails() {
    let textToRead = `Invoice Number: ${document.getElementById("invNumber").value}. 
                      PO Number: ${document.getElementById("poNumber").value}. 
                      Supplier: ${document.getElementById("supplierName").value}. 
                      Total Amount: ${document.getElementById("amount").value}. 
                      Discount: ${document.getElementById("discount").value}. 
                      Tax Amount: ${document.getElementById("taxAmount").value}. 
                      VAT: ${document.getElementById("vat").value}. 
                      SGST: ${document.getElementById("sgst").value}. 
                      CGST: ${document.getElementById("cgst").value}. 
                      IGST: ${document.getElementById("igst").value}. 
                      Invoice Amount: ${document.getElementById("invAmount").value}.`;

    let speech = new SpeechSynthesisUtterance();
    speech.text = textToRead;
    speech.lang = "en-US";
    speech.rate = 1.0;
    speech.volume = 1.0;

    window.speechSynthesis.speak(speech);
}
