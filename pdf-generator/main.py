# coding:utf-8

import os
import sys
import re
import optparse
import json

script_path = os.path.dirname(os.path.realpath(__file__))
def AdjustPath(path):
  global script_path
  return os.path.join(script_path, path)
tmp_dir = AdjustPath('tmp')
merge_tmp_file = 'merge.md'

src_lang_md_files = []
dest_lang_md_files = []

def checkRef(line):
 p = re.compile('\[\[.*\]\]')
 return p.findall(line)

def checkLink(line):
  line = line.strip()
  if line[0] == '[':
    bracket_end = line.find(']', 1)
    if bracket_end > 1:
      k = line[0:bracket_end + 1]
      comma = line.find(':', bracket_end + 1)
      if comma > bracket_end:
        v = line[comma + 1:]
        return (True, (k.strip(), v.strip()))
  return (False, None)

def checkNextStepHeader(config, line):
  next_step = config['next_step'].encode('utf-8')
  return line.find(next_step) >= 0

def checkNextStep(is_in_next_step_area, line):
  if is_in_next_step_area:
    line = line.strip()
    return line.startswith('-')
  else:
    return False
  
def PreprocessFile(config, src, dest):
  content = ''
  ref = []
  link = {}
  # . read src and filter content
  with open(AdjustPath(src), 'r') as input:
    is_in_next_step_area = False
    cb_start = True
    for line in input:
      #replace empty or gradle code block mark to xml
      if line.find('```') >= 0:
        if cb_start:
          if line.find('gradle') >= 0 or len(line.strip()) < 5:
            line = '```zsh\r\n'
          cb_start = False
        else:
          line = '```\r\n'
          cb_start = True
      #line = line.strip()
      if len(line.strip()) == 0:
        content = content + line 
        continue
      # judge link
      (is_link,kv) = checkLink(line)
      if is_link:
        (k,v) = kv
        link[k] = v 
      # judge ref
      line_ref = checkRef(line)
      if line_ref:
        ref.extend(line_ref)
      # judge next step
      if not is_in_next_step_area:
        is_in_next_step_area = checkNextStepHeader(config, line)
        if is_in_next_step_area:
          #find header, continue
          continue
      if is_in_next_step_area:
        is_next_step = checkNextStep(is_in_next_step_area, line)
        if is_in_next_step_area and not is_next_step:
          is_in_next_step_area = False
      if not is_in_next_step_area and not is_link:
        content = content + line 
  # . replace ref
  for ref_item in ref:
    raw_ref_item = ref_item.strip('[]')
#    ref_path = '%s.md' % (os.path.join(tmp_dir, raw_ref_item))
    content = content.replace(ref_item, '[%s](#%s)' % (raw_ref_item, raw_ref_item.lower().replace(' ', '-')))
  # . replace link
  for (k,v) in link.items():
    content = content.replace(k,'(%s)'%v)
  # . replace '.png}' to '.png}\', or img in pdf will be float mode and too large
  content = content.replace('.png)', '.png){width=80%, height=90%}\\\r\n')
  # . write dest file
  with open(AdjustPath(dest), 'w') as output:
    output.write(content)

def ProcessMdFiles(config):
  global src_lang_md_files
  global dest_lang_md_files
  for i in range(len(config['lang_md_files'])):
    src = src_lang_md_files[i]
    dest = dest_lang_md_files[i]
    PreprocessFile(config, src, dest)

# merge all pages 
def MergeAllMdFiles(config):
  merged_file_path = os.path.join(tmp_dir, merge_tmp_file)
  with open(AdjustPath(merged_file_path), 'w') as output:
    for i in range(len(config['lang_md_files'])):
      md = dest_lang_md_files[i]
      chapter = config['lang_md_files'][i]
      chapter = u''.join(chapter).encode('utf-8')
      output.write('# ' + chapter[:-3].replace('-',' ') + '\r\n')
      with open(AdjustPath(md), 'r') as input:
        content = input.read()
        output.write(content)
    output.write('# %s\r\n' % (config['api_reference_title'].encode('utf-8')))
    with open(AdjustPath(config['api_reference']),'r') as input:
      content = input.read();
      output.write(content)

  #--hightlight-style pygments (the default), kate, monochrome, espresso, zenburn, haddock, and tango
  #--latex-engine=pdflatex|lualatex|xelatex 
  #--wrap=[auto|none|preserve]
  #--toc: generate 'table of contents'
  #--wrap && --columns: not to break line, no use
  #--highlight-style: code block render style
  #cmd = 'pandoc -f markdown+hard_line_breaks -o %s --latex-engine=xelatex  --toc  --highlight-style=espresso --indented-code-classes=java,cpp,cs,xml,zsh -V mainfont="WenQuanYi Micro Hei" -V fontsize=10pt ' % (config['output_file'])
  cmd = 'pandoc -o %s --latex-engine=xelatex  --reference-links --toc  --highlight-style=espresso --indented-code-classes=java,cpp,cs,xml,zsh -V mainfont="WenQuanYi Micro Hei" -V fontsize=8pt --template=%s' % (AdjustPath(config['output_file']), AdjustPath('template.tex'))

  cmd = cmd + ' ' + merged_file_path
  print '    command:' + cmd
  cmd = u''.join(cmd).encode('utf-8')
  os.system(cmd)

download_files = []
def ClearDownloadFiles():
  global download_files
  for f in download_files:
    os.remove(f)  

def DownloadMdFile(config):
  global download_files
  md_list = config['lang_md_files']
  for i in range(len(md_list)):
    md = md_list[i]
    items = md.split('#')
    if len(items) > 1:
      name = items[0]
      url = items[1]
      print '    Download ' + name + ' from ' + url
      md_dir = AdjustPath(config['md_dir'])
      dest = os.path.join(md_dir, name)
      os.system(('wget -q %s -O %s' % (url, dest)).encode('utf-8'))
      download_files.append(dest)
      config['lang_md_files'][i] = name

def Preprocess(config):
  global src_lang_md_files
  global dest_lang_md_files
  os.system('rm -rf %s' % tmp_dir)
  os.mkdir(tmp_dir)
  DownloadMdFile(config);
  for file in config['lang_md_files']:
    src_lang_md_files.append(os.path.join(config['md_dir'], file))
    dest_lang_md_files.append(os.path.join(tmp_dir, file))

def Postprocess(confit):
   ClearDownloadFiles() 

def LoadConfig(path):
  return json.load(file(AdjustPath(path)))

def ParseOptions():
  parser = optparse.OptionParser()
  parser.add_option("-c", "--config-file", help="config json file path .")  
  options, args = parser.parse_args()
  return options 

def DoMain():
  # parse option
  options = ParseOptions()
  if not options:
    return
  # load config  
  config = LoadConfig(options.config_file)
  # 1. pre process
  Preprocess(config)
  # 2. process 
  ProcessMdFiles(config)
  MergeAllMdFiles(config)
  # 3. post process
  Postprocess(config); 
    
if __name__ == "__main__":
  DoMain()
