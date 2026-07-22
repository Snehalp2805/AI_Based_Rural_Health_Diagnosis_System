<?php
session_start();

$conn = new mysqli("localhost", "root", "", "project_mca");

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$email = trim($_POST['email']);
$password = trim($_POST['password']);

$sql = "SELECT * FROM registration WHERE email='$email'";
$result = $conn->query($sql);

if (!$result) {
    die("Query Failed: " . $conn->error);
}

if ($result->num_rows > 0) {

    $row = $result->fetch_assoc();

    if (password_verify($password, $row['password'])) {

        $_SESSION['user'] = $row['first_name'];

        echo "<script>
                alert('Login Successful');
                window.location.href='index1.html';
              </script>";

    } else {
        echo "<script>
                alert('Wrong Password');
                window.history.back();
              </script>";
    }

} else {
    echo "<script>
            alert('User Not Found');
            window.history.back();
          </script>";
}

$conn->close();
?>