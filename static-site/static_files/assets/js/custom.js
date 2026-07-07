$(document).ready(function () {
  $("#sendMessage").click((e) => {
    e.preventDefault();
    let formData = new FormData();
    formData.append("name", $("#ContactForm-name").val());
    formData.append("email", $("#ContactForm-email").val());
    formData.append("phone", $("#ContactForm-service").val());
    formData.append("message", $("#ContactForm-body").val());

    $.ajax({
      method: "POST",
      url: "/website/contact-us/",
      processData: false,
      contentType: false,
      mimeType: "multipart/form-data",
      data: formData,
      headers: { "X-CSRFToken": csrftoken },
      success: function (res) {
          toastAlert("success", "Message envoyé avec succès");
          ["name", "email", "phone", "message"].forEach((field) => {
          $("#" + field + "_err").html("");
        });

          $("#formId")[0].reset();
      },
      error: function (err) {
        let tabErrors = JSON.parse(err.responseText);
        ["name", "email", "phone", "message"].forEach((field) => {
          $("#" + field + "_err").html(tabErrors[field] || "");
        });
      },
    });
  });
});


function toastAlert(icon, message){
    const Toast = Swal.mixin({
        toast: true,
        position: 'top-end',
        showConfirmButton: false,
        timer: 3000,
        timerProgressBar: true,
        didOpen: (toast) => {
          toast.addEventListener('mouseenter', Swal.stopTimer)
          toast.addEventListener('mouseleave', Swal.resumeTimer)
        }
      })
      
      Toast.fire({
        icon: icon,
        title: message
      })
}