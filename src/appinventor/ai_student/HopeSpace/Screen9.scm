#|
$JSON
{
 "authURL": [
  "ai2.appinventor.mit.edu"
 ],
 "YaVersion": "208",
 "Source": "Form",
 "Properties": {
  "$Name": "Screen9",
  "$Type": "Form",
  "$Version": "27",
  "AlignHorizontal": "3",
  "BackgroundColor": "&HFFFFF8EE",
  "Scrollable": "True",
  "Sizing": "Responsive",
  "ShowListsAsJson": "True",
  "Title": "Gratitude Jar",
  "TitleVisible": "False",
  "ScreenOrientation": "portrait",
  "Uuid": "0",
  "$Components": [
   {
    "$Name": "spTop",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "12",
    "Width": "-2",
    "Uuid": "2932"
   },
   {
    "$Name": "haHeader",
    "$Type": "HorizontalArrangement",
    "$Version": "4",
    "Width": "-2",
    "Image": "card_white.png",
    "Uuid": "2981",
    "$Components": [
     {
      "$Name": "spHeaderL",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Width": "20",
      "Uuid": "2939"
     },
     {
      "$Name": "vaHeaderText",
      "$Type": "VerticalArrangement",
      "$Version": "4",
      "Width": "-2",
      "Uuid": "2974",
      "$Components": [
       {
        "$Name": "spHeaderT",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "Height": "8",
        "Width": "-2",
        "Uuid": "2946"
       },
       {
        "$Name": "lblBrand",
        "$Type": "Label",
        "$Version": "5",
        "Text": "HOPE SPACE",
        "FontSize": "20",
        "TextColor": "&HFF2A9D8F",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "0",
        "Uuid": "2953"
       },
       {
        "$Name": "lblSub",
        "$Type": "Label",
        "$Version": "5",
        "Text": "GRATITUDE JAR",
        "FontSize": "12",
        "TextColor": "&HFF6F8097",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "0",
        "Uuid": "2960"
       },
       {
        "$Name": "spHeaderB",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "Height": "8",
        "Width": "-2",
        "Uuid": "2967"
       }
      ]
     }
    ]
   },
   {
    "$Name": "spOne",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "10",
    "Width": "-2",
    "Uuid": "2988"
   },
   {
    "$Name": "habtnBack",
    "$Type": "HorizontalArrangement",
    "$Version": "4",
    "Width": "-2",
    "AlignHorizontal": "1",
    "Uuid": "3009",
    "$Components": [
     {
      "$Name": "spbtnBack",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Width": "18",
      "Uuid": "2995"
     },
     {
      "$Name": "btnBack",
      "$Type": "Button",
      "$Version": "6",
      "Text": "\u2039  Back",
      "BackgroundColor": "&HFFE8E2F6",
      "TextColor": "&HFF7A63B5",
      "FontSize": "16",
      "FontBold": "True",
      "Shape": "1",
      "Width": "96",
      "Height": "44",
      "Uuid": "3002"
     }
    ]
   },
   {
    "$Name": "spTwo",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "10",
    "Width": "-2",
    "Uuid": "3016"
   },
   {
    "$Name": "lblHeading",
    "$Type": "Label",
    "$Version": "5",
    "Text": "What are you thankful for?",
    "FontSize": "22",
    "TextColor": "&HFF1F2B47",
    "Width": "-2",
    "FontBold": "True",
    "TextAlignment": "1",
    "Uuid": "3023"
   },
   {
    "$Name": "lblIntro",
    "$Type": "Label",
    "$Version": "5",
    "Text": "Drop one in. On a heavy day, pull one back out.",
    "FontSize": "14",
    "TextColor": "&HFF6F8097",
    "Width": "-2",
    "TextAlignment": "1",
    "Uuid": "3030"
   },
   {
    "$Name": "spThree",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "10",
    "Width": "-2",
    "Uuid": "3037"
   },
   {
    "$Name": "haGrateful",
    "$Type": "HorizontalArrangement",
    "$Version": "4",
    "Width": "-2",
    "Image": "card_input.png",
    "Uuid": "3065",
    "$Components": [
     {
      "$Name": "spLGrateful",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Width": "14",
      "Uuid": "3051"
     },
     {
      "$Name": "txtGrateful",
      "$Type": "TextBox",
      "$Version": "6",
      "Hint": "I'm thankful for...",
      "Width": "-2",
      "BackgroundColor": "&H00FFFFFF",
      "TextColor": "&HFF1F2B47",
      "FontSize": "16",
      "MultiLine": "True",
      "Height": "90",
      "Uuid": "3044"
     },
     {
      "$Name": "spRGrateful",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Width": "14",
      "Uuid": "3058"
     }
    ]
   },
   {
    "$Name": "spFour",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "12",
    "Width": "-2",
    "Uuid": "3072"
   },
   {
    "$Name": "btnDrop",
    "$Type": "Button",
    "$Version": "6",
    "Text": "Drop it in the Jar",
    "BackgroundColor": "&HFF2A9D8F",
    "TextColor": "&HFFFFFFFF",
    "FontSize": "17",
    "FontBold": "True",
    "Shape": "1",
    "Width": "-2",
    "Height": "56",
    "Uuid": "3079"
   },
   {
    "$Name": "spFive",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "8",
    "Width": "-2",
    "Uuid": "3086"
   },
   {
    "$Name": "btnPull",
    "$Type": "Button",
    "$Version": "6",
    "Text": "Pull One Out",
    "BackgroundColor": "&HFFE8E2F6",
    "TextColor": "&HFF7A63B5",
    "FontSize": "17",
    "FontBold": "True",
    "Shape": "1",
    "Width": "-2",
    "Height": "56",
    "Uuid": "3093"
   },
   {
    "$Name": "lblJarCount",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "FontSize": "14",
    "TextColor": "&HFF6F8097",
    "Width": "-2",
    "FontBold": "True",
    "TextAlignment": "1",
    "Uuid": "3100"
   },
   {
    "$Name": "spSix",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "8",
    "Width": "-2",
    "Uuid": "3107"
   },
   {
    "$Name": "vcPulled",
    "$Type": "VerticalArrangement",
    "$Version": "4",
    "Width": "-2",
    "Image": "card_mint.png",
    "AlignHorizontal": "3",
    "Uuid": "3156",
    "$Components": [
     {
      "$Name": "spLT",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Height": "20",
      "Width": "-2",
      "Uuid": "3114"
     },
     {
      "$Name": "haPulled",
      "$Type": "HorizontalArrangement",
      "$Version": "4",
      "Width": "-2",
      "Uuid": "3142",
      "$Components": [
       {
        "$Name": "spLPulled",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "Width": "18",
        "Uuid": "3121"
       },
       {
        "$Name": "lblPulled",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "FontSize": "20",
        "TextColor": "&HFF1F2B47",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "1",
        "Height": "110",
        "Uuid": "3128"
       },
       {
        "$Name": "spRPulled",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "Width": "18",
        "Uuid": "3135"
       }
      ]
     },
     {
      "$Name": "spLB",
      "$Type": "Label",
      "$Version": "5",
      "Text": "",
      "Height": "20",
      "Width": "-2",
      "Uuid": "3149"
     }
    ]
   },
   {
    "$Name": "spBottom",
    "$Type": "Label",
    "$Version": "5",
    "Text": "",
    "Height": "16",
    "Width": "-2",
    "Uuid": "3163"
   },
   {
    "$Name": "TinyDB1",
    "$Type": "TinyDB",
    "$Version": "1",
    "Uuid": "3170"
   },
   {
    "$Name": "Notifier1",
    "$Type": "Notifier",
    "$Version": "6",
    "Uuid": "3177"
   }
  ]
 }
}
|#