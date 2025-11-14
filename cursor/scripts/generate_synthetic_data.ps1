$ErrorActionPreference = "Stop"
$rand = [System.Random]::new(42)

function New-Date([int]$daysBack) {
    return (Get-Date).AddDays(-1 * $rand.Next(0, $daysBack)).ToString("s")
}

function Money([double]$value) {
    return [Math]::Round($value, 2)
}

$firstNames = @(
    "Ava","Liam","Noah","Emma","Olivia","Ethan","Sophia","Mason","Isabella","Logan",
    "Mia","Lucas","Charlotte","Harper","Amelia","Elijah","James","Evelyn","Benjamin","Henry",
    "Grace","Chloe","Nora","Caleb","Wyatt"
)
$lastNames = @(
    "Johnson","Smith","Brown","Davis","Miller","Wilson","Moore","Taylor","Anderson","Thomas",
    "Jackson","White","Harris","Martin","Thompson","Garcia","Martinez","Robinson","Clark","Rodriguez",
    "Lewis","Lee","Walker","Hall","Allen"
)
$loyaltyTiers = @("bronze","silver","gold","platinum")

$customers = for ($i = 0; $i -lt 25; $i++) {
    $first = $firstNames[$i]
    $last = $lastNames[$i]
    [pscustomobject]@{
        customer_id = ("C{0:d4}" -f ($i + 1))
        first_name  = $first
        last_name   = $last
        email       = ("{0}.{1}@example.com" -f $first.ToLower(), $last.ToLower())
        phone       = ("+1-202-555-{0}" -f $rand.Next(1000, 9999))
        created_at  = New-Date 365
        loyalty_tier = $loyaltyTiers[$rand.Next(0, $loyaltyTiers.Count)]
    }
}

$productTemplates = @(
    @{name="Wireless Earbuds"; category="Electronics"},
    @{name="Smartphone Stand"; category="Electronics"},
    @{name="4K Monitor"; category="Electronics"},
    @{name="Espresso Maker"; category="Home"},
    @{name="Air Fryer"; category="Home"},
    @{name="Robot Vacuum"; category="Home"},
    @{name="Scented Candle Set"; category="Beauty"},
    @{name="Skincare Bundle"; category="Beauty"},
    @{name="Yoga Mat"; category="Outdoors"},
    @{name="Camping Lantern"; category="Outdoors"},
    @{name="Hiking Backpack"; category="Outdoors"},
    @{name="Board Game Set"; category="Toys"},
    @{name="STEM Kit"; category="Toys"},
    @{name="Building Blocks"; category="Toys"},
    @{name="Thriller Novel"; category="Books"},
    @{name="Cookbook"; category="Books"},
    @{name="Wireless Charger"; category="Electronics"},
    @{name="Smart Thermostat"; category="Home"},
    @{name="Noise-canceling Headphones"; category="Electronics"},
    @{name="Desk Organizer"; category="Home"},
    @{name="Water Bottle"; category="Outdoors"},
    @{name="Gaming Mouse"; category="Electronics"},
    @{name="LED Strip Lights"; category="Home"},
    @{name="Portable Speaker"; category="Electronics"},
    @{name="Fitness Tracker"; category="Electronics"}
)

$products = for ($i = 0; $i -lt $productTemplates.Count; $i++) {
    $template = $productTemplates[$i]
    [pscustomobject]@{
        product_id = ("P{0:d4}" -f ($i + 1))
        name       = $template.name
        category   = $template.category
        price      = Money(15 + ($rand.NextDouble() * 435))
        stock      = $rand.Next(25, 251)
        created_at = New-Date 400
    }
}

$shippingMethods = @("standard","express","same_day")
$orderStatuses = @("processing","fulfilled","shipped","delivered")
$paymentMethods = @("card","paypal","bank_transfer","wallet")
$paymentStatuses = @("authorized","captured","refunded")

$orders = @()
$orderItems = @()
$payments = @()

for ($i = 1; $i -le 30; $i++) {
    $orderId = ("O{0:d4}" -f $i)
    $customer = $customers[$rand.Next(0, $customers.Count)]
    $orderDate = New-Date 120
    $lineCount = $rand.Next(1, 5)
    $indices = @()
    while ($indices.Count -lt $lineCount) {
        $idx = $rand.Next(0, $products.Count)
        if (-not ($indices -contains $idx)) { $indices += $idx }
    }
    $total = 0.0
    $lineNumber = 1
    foreach ($idx in $indices) {
        $product = $products[$idx]
        $quantity = $rand.Next(1, 4)
        $lineTotal = Money($product.price * $quantity)
        $total += $lineTotal
        $orderItems += [pscustomobject]@{
            order_item_id = ("OI{0:d4}-{1}" -f $i, $lineNumber)
            order_id      = $orderId
            product_id    = $product.product_id
            quantity      = $quantity
            unit_price    = $product.price
            line_total    = $lineTotal
        }
        $lineNumber++
    }
    $total = Money($total)
    $orders += [pscustomobject]@{
        order_id        = $orderId
        customer_id     = $customer.customer_id
        order_date      = $orderDate
        status          = $orderStatuses[$rand.Next(0, $orderStatuses.Count)]
        shipping_method = $shippingMethods[$rand.Next(0, $shippingMethods.Count)]
        total_amount    = $total
    }
    $payments += [pscustomobject]@{
        payment_id      = ("PAY{0:d4}" -f $i)
        order_id        = $orderId
        payment_date    = $orderDate
        amount          = $total
        method          = $paymentMethods[$rand.Next(0, $paymentMethods.Count)]
        status          = $paymentStatuses[$rand.Next(0, $paymentStatuses.Count)]
        transaction_ref = ("TXN{0:d6}" -f $i)
    }
}

$null = New-Item -ItemType Directory -Path "data" -ErrorAction SilentlyContinue

$customers | ConvertTo-Json -Depth 5 | Set-Content -Path "data/customers.json"
$products | ConvertTo-Json -Depth 5 | Set-Content -Path "data/products.json"
$orders | ConvertTo-Json -Depth 5 | Set-Content -Path "data/orders.json"
$orderItems | ConvertTo-Json -Depth 5 | Set-Content -Path "data/order_items.json"
$payments | ConvertTo-Json -Depth 5 | Set-Content -Path "data/payments.json"

