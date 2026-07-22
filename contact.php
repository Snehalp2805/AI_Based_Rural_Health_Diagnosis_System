<?php

$conn = mysqli_connect("localhost", "root", "", "your_database");

if (!$conn) {
    die("Connection failed: " . mysqli_connect_error());
}

$name = $_POST['name'];
$email = $_POST['email'];
$subject = $_POST['subject'];
$message = $_POST['message'];

$sql = "INSERT INTO contact_messages (name, email, subject, message)
        VALUES ('$name', '$email', '$subject', '$message')";

if (mysqli_query($conn, $sql)) {

    echo "<script>
            alert('Message sent successfully!');
            window.location.href='contact.html';
          </script>";

} else {

    echo "<script>
            alert('Error sending message');
            window.location.href='contact.html';
          </script>";
}

mysqli_close($conn);

?>