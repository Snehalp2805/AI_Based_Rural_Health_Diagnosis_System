<?php
$conn = new mysqli("localhost", "root", "", "project_mca");

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$first = $_POST['first_name'];
$last = $_POST['last_name'];
$email = $_POST['email'];
$phone = $_POST['phone'];
$gender = $_POST['gender'];
$password = password_hash($_POST['password'], PASSWORD_DEFAULT);

$sql = "INSERT INTO registration 
(first_name, last_name, email, phone, gender, password) 
VALUES ('$first', '$last', '$email', '$phone', '$gender', '$password')";

if ($conn->query($sql) === TRUE) {
    echo "<script>
            alert('Registered Successfully');
            window.location='login.html';
          </script>";
} else {
    echo "Error: " . $conn->error;
}

$conn->close();
?>