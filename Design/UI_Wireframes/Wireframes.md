
<!DOCTYPE html>
<html>
<head>
<title>Explore Nepal - Wireframes</title>
<style>
body {
    font-family: Arial, sans-serif;
    background: #f4f4f4;
    padding: 20px;
}
h1, h2 {
    text-align: center;
}
.container {
    background: white;
    padding: 20px;
    margin: 25px auto;
    max-width: 900px;
    border: 2px solid #333;
}
.navbar {
    border: 2px solid black;
    padding: 15px;
    text-align: center;
    font-weight: bold;
}
.hero {
    border: 2px dashed black;
    padding: 50px;
    text-align: center;
    margin-top: 15px;
}
.cards {
    display: flex;
    gap: 15px;
    margin-top: 20px;
}
.card {
    border: 2px solid gray;
    padding: 30px;
    flex: 1;
    text-align: center;
}
.section {
    border: 2px dashed gray;
    padding: 20px;
    margin-top: 20px;
}
button {
    padding: 10px 20px;
    margin: 10px;
}
input {
    padding: 10px;
    margin: 5px;
}
</style>
</head>
<body>

<h1>EXPLORE NEPAL WEBSITE</h1>

<div class="container">
<h2>1. PUBLIC WEBSITE</h2>

<div class="navbar">
LOGO | HOME | DESTINATIONS | ITINERARIES | CONTACT
</div>

<div class="hero">
<h2>Explore the Beauty of Nepal</h2>
<p>Discover amazing destinations in Nepal</p>
<input type="text" placeholder="Search destinations">
<button>Search</button>
</div>

<h3>Popular Destinations</h3>
<div class="cards">
<div class="card">Image Placeholder<br><br>Pokhara</div>
<div class="card">Image Placeholder<br><br>Kathmandu</div>
<div class="card">Image Placeholder<br><br>Chitwan</div>
</div>

<div class="section">
<h3>2. DESTINATION DETAILS</h3>
<p>Destination Image and Description</p>
<p>Available Itineraries</p>
<p>Transportation Information</p>
<p>Hotel Information</p>
</div>

<div class="section">
<h3>3. CONTACT / INQUIRY FORM</h3>
<input placeholder="Full Name"><br>
<input placeholder="Email"><br>
<input placeholder="Destination"><br>
<textarea placeholder="Your Inquiry"></textarea><br>
<p>Disclaimer: This is a non-binding inquiry, not a confirmed booking.</p>
<button>Submit Inquiry</button>
</div>
</div>

<div class="container">
<h2>4. ADMIN PANEL</h2>

<div class="section">
<h3>Admin Login</h3>
<input placeholder="Username"><br>
<input placeholder="Password"><br>
<button>Login</button>
</div>

<div class="section">
<h3>Admin Dashboard</h3>
<div class="cards">
<div class="card">Manage Destinations</div>
<div class="card">Manage Itineraries</div>
<div class="card">Manage Inquiries</div>
</div>
</div>

<div class="section">
<h3>Content Management (CRUD)</h3>
<p>Destinations: Add | View | Edit | Delete</p>
<p>Itineraries: Add | View | Edit | Delete</p>
<p>Status: Active / Inactive</p>
</div>

<div class="section">
<h3>Inquiry Management</h3>
<p>View submitted inquiries</p>
<p>Update inquiry status</p>
</div>
</div>

</body>
</html>
