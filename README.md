# ELECTRONIC MUSIC FOR ALL
#### Video Demo:  <https://youtu.be/Cf57NUqwaHA>
#### Description: Electronic music web app with multimedia elements dynamically managed based on user preferences and played via audiovisual players

![ELECTRONIC MUSIC FOR ALL LOGO](/static/image/DNA.jpg)

## INTRODUCTION
### What is the project
The realization, in the form of the Web App, has the objective to present a simplified and synthetic online educational form that brings people closer to the knowledge and study of avant-garde electronic music. The individually drawn up project includes the theoretical, audio and audiovisual materials present in the different sections prepared for use.
>The project, based exclusively on local data exchange, required the generation of algorithms similar to those used by databases for their retrieval;
>>We have also paid attention to the preferences of the visitor user with the continuous updating of content related to his choices.

## DEVELOPMENT
### What it contains

| HTML   | CSS    | JAVASCRIPT | BOOTSTRAP | FLASK |
|  ----- | -----  |  -----     | -----     | ----- |
| Page structure  | Page style |  Dynamic interaction with ***JSON*** data   |  Carousel and icons    | Routes and code optimization|

The project contains the structural part developed in **HTML** language for managing the markup, together with the management of the graphic and animation part entrusted to **CSS**, with the dynamic generation part of the sections prearranged in **JAVASCRIPT**.
Each dynamically generated page uses an asynchronous function called ```async``` to load **JSON** file data through the ```fetch``` functionality for embedding.
The execution of the application depends on the **FLASK** framework which has allowed the optimization of the pages including repetitive portions of code to be recalled, in addition to the management concerning the routes for access to the same pages.

### What each of the files does
In the main project folder called "***project***", there are:

- **static**, folder with subfolders containing *CSS* style files, *JSON* files for data exchange and dynamic site generation, *JAVASCRIPT* file for mobile menu generation, audio attachments, audiovisual and images.
- **templates**, a folder that includes all the *HTML* files needed for page structuring and screen display. Within the templates folder, there are 15 **HTML** files:
  - **head.html**, where you define the text encoding characteristics, display mode, links to *BOOTSTRAP* libraries for *CSS*, icons and scripts, as well as the dynamically edited page title.

  - **header.html**, where the redundant part is defined for each page and related to the site logo and the menu to access the different sections.
  - **submenu.html**, the layout part to the left of the page with quick links for accessing *Github*, *Linkedin* and *email* references.
  - **footer.html**, the bottom menu where you can access the various parts of the site.
  - **index.html**, a page that consists of a carousel with the 5 most recent articles added in the *JSON* file with a three-second timer. Each article has a button to access it. There are also preview sections for the biography, cv and contacts with icons and buttons for immediate access. The sound section, with button for quick access, which lists the first two tracks in the *JSON* visible with their respective covers. The third section of the page consists of two elements, images and searches, which link to related sections via click-through access. The last section is related to video, developed in a mirror way to the audio part.
  -**biography.html**, a page that contains the biography with links to the keywords in the text, or links to the pages of the mentioned elements.
  - **cv.html**, page developed on a table and containing the work carried out during the relevant periods in the field of work and education. For quick reference, a secondary menu has been set up at the top with links to sections on the same page.
  - **articles.html**, which contains all the research articles developed. At the top of the page, a secondary menu has been inserted to exclude the *JSON* file, which allows you to select only items related to areas of interest. Each preview article refers to the integral element.
  - **article.html**, window dedicated to the presentation of the individual search article. It is characterized by a three-column layout and dynamic generation of the articles, which can contain inside external video resources in preview from youtube or graphic representations.
  - **sounds.html**, similar to articles, collects a preview of all audio files in the web app. This page also has a sub-menu that selects only the audios for the categories of interest. Each audio refers to a dedicated page created dynamically and based on *JSON* element.
  - **sound.html**, a window composed mainly of an audio player that loads the selected file in the sound gallery, reporting its salient information, and allowing to play, pause, proceed to the next or previous track, Move ten seconds before or after, set playback speed, volume, playback preferences or autoplay. Total and partial minutes are also provided. Under the audio player there is a carellata of four tracks with the same genre as the one in focus. It is possible to view further tracks of the same genre by clicking on the back and forth arrows. The development of the audio player and the carellata, both based on reading *JSON* files, required an important algorithmic development entirely in pure *JAVASCRIPT*.
  -**videos.html**, a page that shows previews of the videos. The same videos can be screened using the gender-sensitive sub-menu.
  - **video.html**, page that consists mainly of the video player with loading from *JSON* files, as for audio, of the salient information, of the video file, providing the play, the pause, the proceed to the next track or the previous one, Move ten seconds before or after, set playback speed, volume, playback preferences or autoplay. Total and partial minutes are also provided. Following the audio player there is a carellata of four audiovisual compositions in preview having the same genre as that in focus.
  You can view more videos of the same genre by clicking on the back and forth arrows. The development of the video player and the carellata, both based on reading *JSON* files, required an important algorithmic development entirely in pure *JAVASCRIPT*.
  -**images.html**, a gallery of previewed images, with the title overlaid on the mouse over the element, images that can be inspected by means of a popup-type magnification, which returns the image flanked by the title and description with icons to move to the next or previous element; There is also the icon for closing which can still be done by clicking outside of the popup container. As with sound and video, images have a sub-menu for gender selection. The whole thing has been developed in pure *JAVASCRIPT* and uses the *JSON* file containing the useful information for the generation of the elements described above.
  - **contact.html**, a simple three-column layout window which contains the references for contacts, the creator’s image and a location map.
- **app.py**, *PYTHON* file for running the application via *FLASK*.
- **README.md**, a file that describes the structure, operation and purpose of what is proposed.
Within the "***static***" folder, there are:
- **audio**, folder containing 9 mp3 audio files of electronic, classical and pop genres.
- **audiovisual**, folder containing 2 audiovisual files, one of experimental and the other commercial.
- **image**, folder with all photos, graphics and covers used in homepage, articles, audio player, video player, picture gallery and contacts.
- **css**, folder containing 11 files with graphic and animation styles for each *HTML* file of the application for which graphics management is also available for the three device formats desktop, tablet and smartphone:

    - **general.css**, a file dedicated to the web app style in the common parts of all pages, such as header, menu, submenu and footer. It also serves for formatting the secondary menu in pages with two-column layout, managing links related to *Github*, *Linkedin* and *email*. This element also manages the drop-down menu for the sections of the application visible to mobile devices.
    - **home.css**, style related to the main page where you acted for the modification of the carousel, for the insertion in the lower part of a section grid of three columns containing the previews related to biography, cv and contacts with their icons, and then insert a line relating to the sounds with dynamic insertion of the covers of preview songs. Then the next line is divided into two macro elements: the first one related to images, with previews created dynamically by reading the *JSON* file, similar to what happens for the adjacent element and related to searches. The page ends with a line created for the video part, mirrored to the sound, with preview images taken through dynamic reading by means of *JAVASCRIPT* of the data present on the *JSON* file.
    - **biography.css**, which allows coloring and other embellishments to the section concerning the biography.
    - **cv.css**, where the style refers to the tabular element containing educational and work experiences. The part is also used to manage the secondary menu that allows easy movement between the various sections of the cv.
    - **articles.css**, section where a grid is generated from three elements per line interspersed with an entire line element. The first part contains preview articles while the full-line element includes external advertisements that are updated by reading the dedicated *JSON* file. The style also concerns the management of the gender selection menu that acts as a screener for loading items according to the user’s interests. This element has been developed in pure *JAVASCRIPT* for the algorithmic part.
    - **article.css**, with three-column layout, the first for the article preview icon and the secondary menu on external references, the second for the written article and the management of external videos uploaded via youtube, as well as for graphic tables, while the third column is dedicated to imaginary sponsors of the page.
    At the base of this layout is a full-width line containing a carellata with 4 previews related to articles related to that read, dynamically generated altraverso algorithm developed entirely in *JAVASCRIPT* with data reading on json files. Such carellata allows to view further related through the use of arrow buttons to the right, for additional elements, or to the left for previous ones.
    - **sounds.css**, graphical style management for the audio file page, with grid graphics of three elements per square line, with transition when the cursor passes over each element and consecutive dimming of the icon and activation of the arrow for play. Similar to the search articles, there is a selection menu in the upper right for preferred music genres, also developed in pure *JAVASCRIPT*.
    - **soundplayer.css**, dedicated to the graphics of the audio player developed entirely in *JAVASCRIPT* for the dynamic part. The reader presents the cover preview, the background also based on the cover, as well as the descriptive features. The player also features current playback time, song duration, tools for play, pause, move forward or backward 10 seconds of the reading point and the instrument to go to the next or previous track. The volume control or its exclusion is also provided with intuitive graphics, the reading speed and the possibility to insert the autoplay for the playback function. All user preferences are stored as temporary files via the ```localstorage``` feature. In addition to the player there is a series of 4 preview images related to related songs of the same genre as the chosen one, with the possibility of scrolling through additional arrows to the right for the next ones, and to the left for the previous ones. Element, the latter, developed entirely in *JAVASCRIPT* with data reading on *JSON* files.
    - **videos.css**, an element for managing on-screen video previews in rectangular format, arranged in a grid of three elements per line, with representation of a play arrow and darkening of the preview icon when moving the cursor over the individual elements.
    - **videoplayer.css**, necessary for the graphic arrangement of the audio-visual player, which manages the text information of the multimedia content being played, the current reading point and the duration of the movie. Together, as with audio, there are features for controlling the volume and its deactivation, the possibility to set the reading speed and preference regarding autoplay. There is a play/pause button, the one to move the reading point forward 10 seconds or back just that much, as well as the buttons to access the next track or the previous one. Below the player, similar to what happens for audio, there is a carellata of 4 elements of genre related to the chosen video, with arrow buttons to view additional elements in addition to those visible or to return to the previous ones.
    - **images.css**, section dedicated to the management of previews for the images present in the application, with transition on the preview icon and pop-up title with background dimming when moving the cursor over the image. This style also allows you to graphically manage the popup image, generated after clicking on the preview, divided into two main columns where in the first there is the image and in the second the title with the description. The other two auxiliary columns at the ends serve to navigate the images to the next and previous one. In addition, an element has been inserted for closing which can be done by clicking outside the image and description area. The whole mechanics for managing the popup has been developed in pure *JAVASCRIPT* with data reading in *JSON*. When an image is opened, the gallery scrolling takes place between images related to that chosen one. In fact, even in the secondary menu, as for sounds and videos, there is the possibility to choose frames according to genre or genres of preference.
    - **contact.css**, with three columns of layout, indicates the *Github*, *Linkedin* and *email* references in the first, the author’s image in the second and the map with the location in the third.

- **js**, folder containing a *JAVASCRIPT* file **menu_mobile.js** useful for external loading in HTML files and prepared for menu management on mobile devices.
- **json**, folder containing 6 sheets in the *JSON* language for processing data and generating dynamic elements within the various sections of the application, of which:
    - **advDB.json**, for creating advertisements

    - **articleDB.json**, for the generation of electronic music articles
    - **careerDB.json**, for dynamically uploading a summary of the author’s presentation to the homepage
    - **imageDB.json**, for image gallery generation
    - **soundsDB.json**, for generating audio elements and uploading them to the player
    - **videosDB.json**, for generating video elements and uploading to the player

## CONCLUSIONS
### Discussion of design choices
The initial objectives have been achieved, that is to develop a web app entirely in *HTML*, *CSS*, *JAVASCRIPT* and *FLASK* without having to depend on external libraries for the audio player, the video one and the gallery of popup images.
The same was true for the creation of a drop-down menu for the mobile version, which was developed entirely in *JAVASCRIPT*.
>It was therefore arbitrarily decided not to use database languages like *SQL* or *MQL*, but to create algorithms that function like them.

The only library used, *BOOTSTRAP*, was applied to the "*Home*" page, limited to the article carousel, although it would have been possible to generate a similar device from scratch.
Another goal was to remember user preferences locally, both during multimedia playback and when offering content related to their interests. The project is therefore considered complete, having achieved the initial objectives and functioning correctly in every aspect.

## BIBLIOGRAPHY

- [**HTML**](https://html.spec.whatwg.org/) https://html.spec.whatwg.org/
- [**CSS**](https://www.w3.org/TR/css/) https://www.w3.org/TR/css/
- [**JAVASCRIPT**](https://developer.mozilla.org/en-US/docs/Web/JavaScript) https://developer.mozilla.org/en-US/docs/Web/JavaScript
- [**BOOTSTRAP**](https://getbootstrap.com/) https://getbootstrap.com/

***
