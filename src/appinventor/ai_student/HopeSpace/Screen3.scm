#|
$JSON
{
 "authURL": [
  "ai2.appinventor.mit.edu"
 ],
 "YaVersion": "208",
 "Source": "Form",
 "Properties": {
  "$Name": "Screen3",
  "$Type": "Form",
  "$Version": "27",
  "AlignHorizontal": "3",
  "BackgroundColor": "&HFFFFF8EE",
  "Scrollable": "True",
  "Sizing": "Responsive",
  "ShowListsAsJson": "True",
  "Title": "My Reflection Journal",
  "TitleVisible": "False",
  "ScreenOrientation": "portrait",
  "Uuid": "0",
  "$Components": [
   {
    "$Name": "spTopPage",
    "$Type": "VerticalArrangement",
    "$Version": "4",
    "Width": "-2",
    "Height": "8",
    "Uuid": "1553",
    "$Components": []
   },
   {
    "$Name": "haPage",
    "$Type": "HorizontalArrangement",
    "$Version": "4",
    "Width": "-2",
    "Uuid": "1581",
    "$Components": [
     {
      "$Name": "spPageL",
      "$Type": "HorizontalArrangement",
      "$Version": "4",
      "Width": "16",
      "Height": "1",
      "Uuid": "1560",
      "$Components": []
     },
     {
      "$Name": "vaContent",
      "$Type": "VerticalArrangement",
      "$Version": "4",
      "Width": "-2",
      "AlignHorizontal": "3",
      "Uuid": "1567",
      "$Components": [
       {
        "$Name": "haBar",
        "$Type": "HorizontalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "48",
        "AlignHorizontal": "1",
        "AlignVertical": "2",
        "Uuid": "1364",
        "$Components": [
         {
          "$Name": "btnBack",
          "$Type": "Button",
          "$Version": "6",
          "Text": "\u2039  Back",
          "BackgroundColor": "&H00FFFFFF",
          "TextColor": "&HFF5B4694",
          "FontSize": "16",
          "FontBold": "True",
          "Image": "btn_back.png",
          "Shape": "1",
          "Width": "88",
          "Height": "48",
          "Uuid": "1343"
         },
         {
          "$Name": "spBarGap",
          "$Type": "HorizontalArrangement",
          "$Version": "4",
          "Width": "12",
          "Height": "1",
          "Uuid": "1350",
          "$Components": []
         },
         {
          "$Name": "vaBarText",
          "$Type": "VerticalArrangement",
          "$Version": "4",
          "Width": "-2",
          "AlignVertical": "2",
          "Uuid": "1357",
          "$Components": [
           {
            "$Name": "lblBrand",
            "$Type": "Label",
            "$Version": "5",
            "Text": "HOPE SPACE",
            "FontSize": "12",
            "TextColor": "&HFF1E7A6E",
            "Width": "-2",
            "FontBold": "True",
            "TextAlignment": "0",
            "Uuid": "1336"
           }
          ]
         }
        ]
       },
       {
        "$Name": "spBarGap2",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "4",
        "Uuid": "1371",
        "$Components": []
       },
       {
        "$Name": "lblHeading",
        "$Type": "Label",
        "$Version": "5",
        "Text": "What is on your heart today?",
        "FontSize": "18",
        "TextColor": "&HFF1F2B47",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "1",
        "Uuid": "1378"
       },
       {
        "$Name": "spOne",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "8",
        "Uuid": "1385",
        "$Components": []
       },
       {
        "$Name": "vcInput",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "176",
        "Image": "input_plain.png",
        "AlignHorizontal": "3",
        "Uuid": "1434",
        "$Components": [
         {
          "$Name": "spTInput",
          "$Type": "VerticalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "8",
          "Uuid": "1392",
          "$Components": []
         },
         {
          "$Name": "haInput",
          "$Type": "HorizontalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "160",
          "Uuid": "1420",
          "$Components": [
           {
            "$Name": "spLInput",
            "$Type": "HorizontalArrangement",
            "$Version": "4",
            "Width": "12",
            "Height": "1",
            "Uuid": "1399",
            "$Components": []
           },
           {
            "$Name": "txtReflection",
            "$Type": "TextBox",
            "$Version": "6",
            "Hint": "Write your reflection here...",
            "Width": "-2",
            "BackgroundColor": "&HFFFFFFFF",
            "TextColor": "&HFF1F2B47",
            "FontSize": "16",
            "MultiLine": "True",
            "Height": "160",
            "Uuid": "1406"
           },
           {
            "$Name": "spRInput",
            "$Type": "HorizontalArrangement",
            "$Version": "4",
            "Width": "12",
            "Height": "1",
            "Uuid": "1413",
            "$Components": []
           }
          ]
         },
         {
          "$Name": "spBInput",
          "$Type": "VerticalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "8",
          "Uuid": "1427",
          "$Components": []
         }
        ]
       },
       {
        "$Name": "spTwo",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "16",
        "Uuid": "1441",
        "$Components": []
       },
       {
        "$Name": "btnSave",
        "$Type": "Button",
        "$Version": "6",
        "Text": "Save Reflection",
        "BackgroundColor": "&HFF1E7A6E",
        "TextColor": "&HFFFFFFFF",
        "FontSize": "18",
        "FontBold": "True",
        "Shape": "1",
        "Width": "-2",
        "Height": "56",
        "Uuid": "1448"
       },
       {
        "$Name": "spStat",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "8",
        "Uuid": "1455",
        "$Components": []
       },
       {
        "$Name": "lblStatus",
        "$Type": "Label",
        "$Version": "5",
        "Text": "",
        "FontSize": "16",
        "TextColor": "&HFF1E7A6E",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "1",
        "Uuid": "1462"
       },
       {
        "$Name": "lblPrivacy",
        "$Type": "Label",
        "$Version": "5",
        "Text": "Your reflections stay on this device.",
        "FontSize": "14",
        "TextColor": "&HFF55627A",
        "Width": "-2",
        "TextAlignment": "1",
        "Uuid": "1469"
       },
       {
        "$Name": "spFive",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "24",
        "Uuid": "1476",
        "$Components": []
       },
       {
        "$Name": "lblPast",
        "$Type": "Label",
        "$Version": "5",
        "Text": "Saved reflections",
        "FontSize": "14",
        "TextColor": "&HFF55627A",
        "Width": "-2",
        "FontBold": "True",
        "TextAlignment": "0",
        "Uuid": "1483"
       },
       {
        "$Name": "spPastGap",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "8",
        "Uuid": "1490",
        "$Components": []
       },
       {
        "$Name": "vcList",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "160",
        "Image": "list_card_160.png",
        "AlignHorizontal": "3",
        "Uuid": "1539",
        "$Components": [
         {
          "$Name": "spTList",
          "$Type": "VerticalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "8",
          "Uuid": "1497",
          "$Components": []
         },
         {
          "$Name": "haList",
          "$Type": "HorizontalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "144",
          "Uuid": "1525",
          "$Components": [
           {
            "$Name": "spLList",
            "$Type": "HorizontalArrangement",
            "$Version": "4",
            "Width": "8",
            "Height": "1",
            "Uuid": "1504",
            "$Components": []
           },
           {
            "$Name": "lvEntries",
            "$Type": "ListView",
            "$Version": "9",
            "Width": "-2",
            "Height": "144",
            "BackgroundColor": "&HFFFFFFFF",
            "TextColor": "&HFF1F2B47",
            "TextSize": "18",
            "Uuid": "1511"
           },
           {
            "$Name": "spRList",
            "$Type": "HorizontalArrangement",
            "$Version": "4",
            "Width": "8",
            "Height": "1",
            "Uuid": "1518",
            "$Components": []
           }
          ]
         },
         {
          "$Name": "spBList",
          "$Type": "VerticalArrangement",
          "$Version": "4",
          "Width": "-2",
          "Height": "8",
          "Uuid": "1532",
          "$Components": []
         }
        ]
       },
       {
        "$Name": "spBottom",
        "$Type": "VerticalArrangement",
        "$Version": "4",
        "Width": "-2",
        "Height": "24",
        "Uuid": "1546",
        "$Components": []
       }
      ]
     },
     {
      "$Name": "spPageR",
      "$Type": "HorizontalArrangement",
      "$Version": "4",
      "Width": "16",
      "Height": "1",
      "Uuid": "1574",
      "$Components": []
     }
    ]
   },
   {
    "$Name": "TinyDB1",
    "$Type": "TinyDB",
    "$Version": "1",
    "Uuid": "1588"
   },
   {
    "$Name": "Notifier1",
    "$Type": "Notifier",
    "$Version": "6",
    "Uuid": "1595"
   }
  ]
 }
}
|#