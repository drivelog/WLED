# Creates a fixed-width WLED Bitmap Font for a large 10x20 seven-segment clock.
# The WBF layout follows wled00/fontmanager.h. Only digits and ':' contain
# pixels; the remaining printable ASCII glyphs are deliberately blank.

$outputDirectory = Join-Path $PSScriptRoot 'fonts'
$outputFile = Join-Path $outputDirectory 'clock_10x20_7segment.wbf'
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null

$width = 10
$height = 20
$firstChar = 32
$lastChar = 126
$digitSegments = @{
  '0' = 'abcedf'; '1' = 'bc'; '2' = 'abged'; '3' = 'abgcd'; '4' = 'fgbc';
  '5' = 'afgcd'; '6' = 'afgecd'; '7' = 'abc'; '8' = 'abcdefg'; '9' = 'abfgcd'
}

function Add-Pixel([bool[]]$glyph, [int]$x, [int]$y) {
  if ($x -ge 0 -and $x -lt $width -and $y -ge 0 -and $y -lt $height) {
    $glyph[$y * $width + $x] = $true
  }
}

function Add-Segment([bool[]]$glyph, [char]$segment) {
  switch ($segment) {
    'a' { for ($y = 0; $y -le 1; $y++) { for ($x = 2; $x -le 7; $x++) { Add-Pixel $glyph $x $y } } }
    'b' { for ($x = 8; $x -le 9; $x++) { for ($y = 2; $y -le 8; $y++) { Add-Pixel $glyph $x $y } } }
    'c' { for ($x = 8; $x -le 9; $x++) { for ($y = 11; $y -le 17; $y++) { Add-Pixel $glyph $x $y } } }
    'd' { for ($y = 18; $y -le 19; $y++) { for ($x = 2; $x -le 7; $x++) { Add-Pixel $glyph $x $y } } }
    'e' { for ($x = 0; $x -le 1; $x++) { for ($y = 11; $y -le 17; $y++) { Add-Pixel $glyph $x $y } } }
    'f' { for ($x = 0; $x -le 1; $x++) { for ($y = 2; $y -le 8; $y++) { Add-Pixel $glyph $x $y } } }
    'g' { for ($y = 9; $y -le 10; $y++) { for ($x = 2; $x -le 7; $x++) { Add-Pixel $glyph $x $y } } }
  }
}

$bytes = [System.Collections.Generic.List[byte]]::new()
[void]$bytes.AddRange([byte[]](0x57, $height, $width, 1, 0, $firstChar, $lastChar, 0, 0, 0, 0, 0))
for ($code = $firstChar; $code -le $lastChar; $code++) {
  $glyph = [bool[]]::new($width * $height)
  $character = [char]$code
  if ($digitSegments.ContainsKey($character)) {
    foreach ($segment in $digitSegments[$character].ToCharArray()) { Add-Segment $glyph $segment }
  } elseif ($character -eq ':') {
    foreach ($y in @(5, 6, 14, 15)) { foreach ($x in @(4, 5)) { Add-Pixel $glyph $x $y } }
  }
  for ($bit = 0; $bit -lt ($width * $height); $bit += 8) {
    [byte]$packed = 0
    for ($offset = 0; $offset -lt 8; $offset++) {
      if ($bit + $offset -lt $glyph.Length -and $glyph[$bit + $offset]) { $packed = $packed -bor (1 -shl (7 - $offset)) }
    }
    [void]$bytes.Add($packed)
  }
}
[IO.File]::WriteAllBytes($outputFile, $bytes.ToArray())
Write-Output $outputFile
