<?php
// 🔌 Database connection
$conn = mysqli_connect("localhost", "root", "", "project_mca");

// ❌ Check connection
if (!$conn) {
    die("Connection failed: " . mysqli_connect_error());
}

// 🧾 Get form data safely
$name = mysqli_real_escape_string($conn, $_POST['name']);
$email = mysqli_real_escape_string($conn, $_POST['email']);
$subject = mysqli_real_escape_string($conn, $_POST['subject']);
$message = mysqli_real_escape_string($conn, $_POST['message']);

// 📥 Insert query
$sql = "INSERT INTO feedback (name, email, subject, message)
        VALUES ('$name', '$email', '$subject', '$message')";

// 🚀 Execute
if (mysqli_query($conn, $sql)) {
    echo "<script>
            alert('✅ Feedback submitted successfully!');
            window.location.href='contact.html';
          </script>";
} else {
    echo "❌ Error: " . mysqli_error($conn);
}

// 🔒 Close connection
mysqli_close($conn);
?>