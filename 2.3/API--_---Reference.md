### API Introduction

*** 

## Relevant Interfaces and Parameters for API
###.1 AdSDK
AdsSDK is the initialization control class of ad SDK, which is mainly used for the initialization of SDK. 

Main interface and parameter, 
```cpp
public static void init()
```
**Instruction**：Initialization function of SDK.   

###.2 AdRequest::Builder
AdRequest identifies an ad request，which can use AdReques::Builder to set the parameter of the AdRequest and Build the ad request.
Main interface and parameter:
```cpp
AdRequest& build()
```
**Instruction**：Create AdRequest object.   
  
**Return Value**：Return a newly created AdRequest object. Each ad request should create a new AdRequest object.       

```cpp
Builder& pub(const std::string& pub)
```
**Instruction**：Set pub for request ad.
       
**Parameters**：      

`pub`： Pub for ad request.    

**Return Value**：AdRequest::Builder object.     


```cpp
Builder& testDeviceId(const std::string& testDeviceId)
```
**Instruction**：Set deviceId for testing.

**Parameters**：      

`testDeviceId`： deviceId for testing.

**Return Value**：AdRequest::Builder object.

```cpp
Builder& withParams(const Params& param)
```
**Instruction**：Set additional request parameters for the ad request. This parameter is created by additional Param builder, such as NativeAdRequestParamBuilder (Native ads come with additional ad request parameters). 

**Parameters**：   
`param`： Additional parameter.

**Return Value**：`AdRequest::Builder` object.

###.3 Ad
Identify an ad, you can load ad content via AdRequest. We usually use its sub-class, Banner, InterstitialAd, NativeAd. But only Ad interface is visible. 

Here are the main interface and parameter description for the Ad interface:
```cpp
void setListener(AdListener* listener)
```

**Instruction**：Set ad event listener to listen in to the ad loading status, whether ads are clicked or opened.   

**Parameter**：   

`adListener`： Ad loading listener.

```cpp
void load(const AdRequest& request)
```

**Instruction**：Start to load ad.

**Parameter**：   

`adRequest`： Ad request object, including ad request parameters.

```cpp
void stopLoading()
```
**Instruction**：Stop ad loading.

###.4 AdListener
Ad event listener, is used to watch the loading process and outcome for ads, such as whether ads are successfully loaded or clicked. 

Main interface and parameters:

```cpp
void onLoaded()
```
**Instruction**：Ads are successfully loaded.

```cpp
void onClosed()
```
**Instruction**：Ads are closed.

```cpp
void onOpened()
```
**Instruction**：Ads are opened.  

```cpp
void onClicked()
```
**Instruction**：Ads are clicked. 

```cpp
void onError(const AdError& error)
```
**Instruction**：Error occurs during ad loading.
   
**Parameter**：  
 
`error`： Ad error details.

###.5 AdError
Ad error message, including error code and detailed error message. 

Main error codes, 

|Error code|Corresponding Value|Meaning|
|-----|------|---|
|ERROR_CODE_NETWORK_ERROR|1000|Network error|
|ERROR_CODE_NO_FILL|1001|No match ads|
|ERROR_CODE_INTERNAL_ERROR|1002|Internal error|
|ERROR_CODE_SERVER_ERROR|1003|Server error|
|ERROR_CODE_REMOTE_CLOSED|1004|Remote server is shut down. |
```cpp
int getErrorCode() const
```
**Instruction**：Get error code, as described above
**Return Value**：Return error code  

```cpp
const std::string& getErrorMsg() const
```
**Instruction**：Get error message.

**Return Value**：Return error message.

###.6 Banner

Banner Ads

Main interface and parameters (for other interface please refer to 5.2.3).

```cpp
void setShowRect(int x, int y, int w, int h)
```
**Instruction**：Set the display area for banner. Developers need to convert coordinates.   
**Parameter**：   
`x`： X coordinate on the upper left corner of the display area for banner ads, measured in pixels.   
    
`y`： Y coordinate on the upper left corner of the display area for banner ads, measured in pixels. 
  
`w`： Width of the display area for the banner ad, measured in pixels   

`h`： Height of the display area for the banner ad, measured in pixels   

```cpp
void setShowPosition(int x, int y)
```
**Instruction**：Set the start point of display area for banner..   
**Parameter**：   
`x`： X coordinate on the upper left corner of the display area for banner ads, measured in pixels.   
    
`y`： Y coordinate on the upper left corner of the display area for banner ads, measured in pixels.  

```cpp
void show()
```
**Instruction**：Display ads, use after ads are successfully loaded.   

###.7 InterstitialAd
Interstitial Ad

Main interface and parameters (for other interface please refer to 5.2.3), 
```cpp
void show()
```
**Instruction**：Display ads, use after ads are successfully loaded.    

###.8 NativeAd

Native ads.

Native ads data will be returned to users after successfully acquired, including 4 parts, title, detailed description, icon url and cover image url. Users can access relevant information via the following interface after ads are successfully loaded. 

Main interface and parameters (for other interface please refer to 5.2.3).

```cpp
const std::string& getTitle() const
```

**Instruction**：Get the title for native ad. 

**Return Value**：Return title for native ad.  

```cpp
const std::string& getDescription() const
```

**Instruction**：Get detailed description for native ad.

**Return Value**：Return detailed description for native ad.

```cpp
const std::string& getIconUrl() const
```
**Instruction**：Get icon url for native ad.

**Return Value**：Return icon url for native ad.


```cpp
const std::vector<Image>& getCovers() const
```
**Instruction**：Get all ad covers, in normal condition, Ad SDK will return serveral covers in different size, you can choose one or more to use from them. 

**Return Value**： Covers for ad.  

```cpp
Image filterImageBySize(int width, int height) const
```
**Instruction**： Filter covers with specified size, if any cover matches, return the matched one, or else return a invalid `Image`, you can use the method `Image::isValid` to judge if an image is valid or not.

**Parameter**：   
`width`： Expect image width，in dip。   
`height`： Expect image height，in dip。 
   
**Return Value**：Filter result image, use `Image::isValid` to judge if the image is valid。  

###.9 Util

A helper class for conversion from dip to pixel.

Main interface and parameters：

```cpp
int dp2Pixel(int dp)
```

**Instruction**：convert dip to pixel.

**Return Value**：pixel value for specified dip value.
